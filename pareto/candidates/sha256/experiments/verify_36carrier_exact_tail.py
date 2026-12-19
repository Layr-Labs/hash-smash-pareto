import base64,hashlib,json,lzma,struct,sys
from fractions import Fraction as F
M=0xFFFFFFFF;M6=(1<<64)-1;R=range
P=[p for p in R(2,312)if all(p%d for d in R(2,p))]
K=[int((p**(1/3)%1)*(1<<32))for p in P]
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:rr(x,2)^rr(x,13)^rr(x,22)
S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25)
s0=lambda x:rr(x,7)^rr(x,18)^(x>>3)
s1=lambda x:rr(x,17)^rr(x,19)^(x>>10)
ch=lambda x,y,z:(x&y)^((~x&M)&z)
mj=lambda x,y,z:(x&y)^(x&z)^(y&z)
DW=(0,)*8+(0x80000000,0xef002000,0x80000000,0xebfbcaa8,0xffdfb000,0,0,0)
P0B_RAW=lzma.decompress(base64.b85decode("{Wp48S^xk9=GL@E0stWa8~^|S5YJf5;06B!sa*hmzl;Tw5Y(KK4>jQANLEl3*t(+caGhx01=H7zqaR&3cjG$c4E(qhV42z+0{C>;(t8Q2#&7_9A)sFImfk1RV8bzuI~I_zttn@O`vIL9hj!1)kWi59CFEc%99X4Y=rWJnQ=w{l=4#dJvHT=8rjQ}lH$JNv(|d#qDhY$v9*6D#_*w~2r}fyfRxD?XsE~ER7f=8NjLHGm3fvszJ8-(UZ5|q1-p+ZLWQ$_MFR^@ajn&JiTl+~67zlg-X9m`6&%g*3<0&y{fQ*&ZnYU%0Stl?HePv?H1~JPrEL4k(&hN1WY|YbBK3ZtKZWcJ|bH)?Zh3DG9IfIZ0BSA)ts-X5*FDl2{#9Uqn{Z9_&e%j$n4|GpACn9ver8gsZ?_`_e=Cq4JHV|NCzjt{>)2&s=)@-8vbUYsH{`_ry#Z@xUrS*M()>jgD<N8!PefENuML0W1U`(nhV-u0prgL6F_FjkyYqyq)?e&sX(V|f@{+3$CKq08eZWn^h#~1Ljt3z!E0Ky!P)Wf60AKzSq`8OE+3WIDP#wD$O1n2y^$+#!WDPBw14o{$;xgD?vYv?44jf4$nX+U0wvyrSxoXuJo@S4U<v#QV{G;tN+TH}fti+E+PB&K130p%dKN4+0}?Uy=HEd#Xv@Oo_POr?G~nmKic4~KH|1yexWc*O%;_d5jEHs@|7uv~k@@8rIA{H?|l9xm!Di@A&~wC}4=r2Uhuh6$!D7p6S(s^;{`%#-m*TaBYgZS#<XmgVWXbt+S{*U;i9QAiv|z3gjHfK8Aj*rQ@hIe>M-&*N36+BqUvmgwg&2TdSJT6o_0Moxlhvs#iUksB2lhw>cRrwVnjSlj`26^GJw$dx6!mzk~l^W~ym8sxms&9!l4Hs>fZa~q|M)zR~)4&CCYTJp|*9t>B=FDEo|Vw`xbm?H4mdYzcW+-$F%+85|9hR_X>3<dlOaQuLdZ)M(XO3eQSvy+Qre4=A~0l5u;*%pFy?$YtMU09Z(wtI)<F)|sh)j`<iy6h{(EsB3=eBAI|m9}@z@oZ&6oBf?d?K_vDc`Vx2$&W^c#=a^HRfBp2A$Q1{A$@`Jw@uP`NjeZ?4#}hHvKH}JFKNoGjg;a%CMhUTVFi(Wk0_LlPZNiOjk?y^Pnwk9><i@bkBJ`O{}wnD?#58Z{g%BrH|H?ujH!J;3M{+lOCY1vgDet7hd>Py8if%600000SHB>!+`n1^00G4ZfD8ZtmB<s+vBYQl0ssI200dcD"))
def cN(cv,m,nr):
 w=list(m)+[0]*max(0,nr-16)
 for i in R(16,nr):w[i]=(s1(w[i-2])+w[i-7]+s0(w[i-15])+w[i-16])&M
 a,b,c,d,e,f,g,h=cv;A=[];E=[]
 for r in R(nr):
  t1=(h+S1(e)+ch(e,f,g)+K[r]+w[r])&M;t2=(S0(a)+mj(a,b,c))&M
  h,g,f,e,d,c,b,a=g,f,e,(d+t1)&M,c,b,a,(t1+t2)&M;A.append(a);E.append(e)
 return tuple((x+y)&M for x,y in zip(cv,(a,b,c,d,e,f,g,h))),A,E,w
def build_s0_inv():
 cl=[s0(1<<j)for j in R(32)]
 ag=[sum(1<<j for j in R(32)if(cl[j]>>i)&1)|(1<<(32+i))for i in R(32)]
 for c in R(32):
  p=next(r for r in R(c,32)if(ag[r]>>c)&1);ag[c],ag[p]=ag[p],ag[c]
  for r in R(32):
   if r!=c and(ag[r]>>c)&1:ag[r]^=ag[c]
 return[sum(1<<i for i in R(32)if(ag[i]>>(32+j))&1)for j in R(32)]
IC=build_s0_inv()
def s0_inv(y):
 x=0
 while y:l=y&-y;x^=IC[l.bit_length()-1];y^=l
 return x
def exact_r18_dp_2pow32(AL17,AL16,AR16,AL15,AR15,AL14):
 c18=((0-AL14)+S0(AL17)+mj(AL17,AL16,AL15))&M
 da15=(AR15-AL15)&M
 cliffs_ok=int(((c18>>16)&1)==0 and(((c18>>17)^(AL17>>17))&1)==0 and((c18>>24)&1)==0 and(((c18>>25)^(AL17>>25))&1)==0)
 tot_old=0;tot_s18=0
 for g3 in R(8):
  s9,s18,s29=g3&1,(g3>>1)&1,(g3>>2)&1
  ds0=((1<<9 if s9==0 else-(1<<9))+(1<<18 if s18==0 else-(1<<18))+(1<<29 if s29==0 else-(1<<29)))&M
  tgt=(-(0xfff00040-da15+ds0))&M
  for mask,val,is_new in((0x01053a03,0x00040000,0),(0x01153a43,0x00140040,1)):
   dp=[0]*32;dp[0]=1
   for b in R(32):
    cb=(c18>>b)&1;m_b=(mask>>b)&1;v_b=(val>>b)&1
    l17,l16,r16=(AL17>>b)&1,(AL16>>b)&1,(AR16>>b)&1;tb=(tgt>>b)&1
    f9=int(b in(11,22,31));f18=int(b in(8,20,31));f29=int(b in(10,19,31))
    nd=[0]*32
    for st,cnt in enumerate(dp):
     if not cnt:continue
     ca=st&1;bm=(st>>1)&1;p9=(st>>2)&1;p18=(st>>3)&1;p29=(st>>4)&1
     for eb in(0,1):
      if m_b and eb!=v_b:continue
      sa=eb+cb+ca;ab=sa&1;nca=sa>>1
      abp=ab^(1 if b==31 else 0)
      ml=(ab&(l17|l16))|((1-ab)&(l17&l16))
      mr=(abp&(l17|r16))|((1-abp)&(l17&r16))
      df=mr-ml-bm
      if(df&1)!=tb:continue
      nbm=1 if df<0 else 0
      np9=p9^(ab if f9 else 0);np18=p18^(ab if f18 else 0);np29=p29^(ab if f29 else 0)
      nd[nca|(nbm<<1)|(np9<<2)|(np18<<3)|(np29<<4)]+=cnt
    dp=nd
   good_p=(s9<<2)|(s18<<3)|(s29<<4)
   ways=sum(dp[ca|(bm<<1)|good_p]for ca in(0,1)for bm in(0,1))
   if is_new:tot_s18+=ways
   else:tot_old+=ways
 return cliffs_ok,tot_old,tot_s18
def main():
 bc=json.loads(sys.stdin.read())
 p0b_ok=0;cvs=set();AL=AR=EL=ER=None
 for i in R(16):
  u=struct.unpack_from("<24I",P0B_RAW,i*96)
  cv,mL=u[:8],u[8:24];mR=[(mL[j]+DW[j])&M for j in R(16)]
  dL,aL,eL,wL=cN(cv,mL,39);dR,aR,eR,wR=cN(cv,mR,39)
  d64L,_,_,_=cN(cv,mL,64);d64R,_,_,_=cN(cv,mR,64)
  if i==0:AL,AR,EL,ER=aL,aR,eL,eR
  sched_ok=int(wL[16]==0x51b443db and wL[17]==0x4034517d and((wR[16]-wL[16])&M)==0xef002000 and((wR[17]-wL[17])&M)==0x80000000 and wL[18:24]==wR[18:24]and((wR[24]-wL[24])&M)==0x06020000 and wL[25]==wR[25]and((wR[26]-wL[26])&M)==0x80000000 and wL[27:39]==wR[27:39])
  if dL==dR and d64L!=d64R and mL!=mR and sched_ok:p0b_ok+=1;cvs.add(cv)
 cliffs_ok,n_old,n_s18=exact_r18_dp_2pow32(AL[17],AL[16],AR[16],AL[15],AR[15],AL[14])
 dp_ok=int(cliffs_ok==1 and n_old==131072 and n_s18==32768 and F(n_s18,1<<32)==F(1,1<<17))
 t31_ok=int(F(3925796801609424505,1<<135)<F(1,1<<17))
 all_ok=int(p0b_ok==16 and len(cvs)==16 and dp_ok==1 and t31_ok==1)
 out=[];live_cvs=set()
 for q in bc["trials"]:
  t=q["trial"];sd=bytes.fromhex(q["seed"])
  u=struct.unpack_from("<24I",P0B_RAW,(t%16)*96)
  cv,mL=u[:8],list(u[8:24]);live_cvs.add(cv)
  _,a3_orig,_,w_orig=cN(cv,mL,18)
  tgt5=list(struct.unpack(">5I",hashlib.shake_256(sd+b"r39-b31-s0bij").digest(20)))
  V=list(mL)
  for k in R(5):
   prev2=tgt5[k-2]if k>=2 else(w_orig[16]if k==0 else w_orig[17])
   V[3+k]=s0_inv((tgt5[k]-s1(prev2)-w_orig[11+k]-V[2+k])&M)
  _,a3_new,_,w_new=cN(cv,V,23)
  bij_ok=int(w_new[16:18]==[0x51b443db,0x4034517d]and w_new[18:23]==tgt5 and a3_new[:3]==a3_orig[:3])
  obs={"p0b_16_39r_ok":p0b_ok,"distinct_p0b_cvs":len(cvs),"cliffs_cleared_ok":cliffs_ok,"r18_unmasked_exact":n_old,"r18_s18mask_exact":n_s18,"r18_2pow17_dp_ok":dp_ok,"t31_bound_ok":t31_ok,"s0_bij_ok":bij_ok}if t==0 else{"ok":int(all_ok and bij_ok),"bij":bij_ok}
  out.append({"trial":t,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":")))
if __name__=="__main__":main()
