import base64,hashlib,json,lzma,struct,sys
from math import*
M=0xFFFFFFFF;B=1<<31;X=(1<<64)-1
R=lambda x,n:(x>>n|x<<32-n)&M
S0=lambda x:R(x,2)^R(x,13)^R(x,22)
S1=lambda x:R(x,6)^R(x,11)^R(x,25)
s1=lambda x:R(x,17)^R(x,19)^x>>10
def P(a,b,c,d,e,f,g,h,w):
 t=(h+S1(e)+(e&f^~e&g)+0x240CA1CC+w)&M
 return(t+S0(a)+(a&b^a&c^b&c)&M,a,b,c,d+t&M,e,f,g)
def G(s):
 while 1:s=s+0x9E3779B97F4A7C15&X;z=(s^s>>30)*0xBF58476D1CE4E5B9&X;z=(z^z>>27)*0x94D049BB133111EB&X;yield z^z>>31
def Q(f):
 F=[9.475326791189999e+35*(x*y*190464.*f)/2.**160 for x,y in((18112.,286343168.),(16960.,286392320.),(16960.,286343168.),(18112.,286392320.))];D=lzma.decompress(base64.b85decode("-~@jIng9Su8<6&D9vu0kzpTgdm3peSR;g`eICq-Os6)0Gm+d?vF=h-jQ~hRnaz2}n$c-&dS*RIDlz5NU8IrSYTQv$|`+Cno?$z{+dVT&2Z86|+p(6!LTZC&6{;%}x1F#d{OQC1bu+Dg3Zh7w^2qK(SQ33<;-@5$b@J0^yX3;IQ*}>QbP?o?Txurfn*BC=(1T2r_vW-0yrY20{6Z%K%`4NazBQ-0{I!S|e2KLgWfC?2;O&1})J4pxH^iX*e^}pn%lJJI&fW*eu?0F0{GQe(^F4)wMHKt;W&J$#i!IjB6zyfeh<2dK?l6pRKQ>YaN^ahkzn-i_p@t&Jzi4?F!&X(Wg5Dh`;WL{f7M2xpCI29hCGP~HL*HnN=L9UK3+#lVwP$M=)Hj_77w7DCEd7>T;Q!{_r*y+2JYwC?mHClWSJLpF0zyddht$ydLnjgns@9kQRvQ~C3KH%qqGNg&Kn$xx_MJ`(*tm-PbWss!`!RQ9&oQ~%@UWkR|>wn&*DM&xb9u}Y@C?nsy)sE5Tp6+7v37s?sCET~96EytmP7C@awb`@p9ua?=w>UNtiu0KmWxMXTWWK~biG9+d%ef~IVI&H{nArZ{^)C>yt2tu<gRSBP*Q61HNFsS%oo&hk9aBQe+B;8$j=`yG0OriBJ<M+Dk5#MZ;?`ZF95ye^U>E(81Zk~h7P$iGOne){1@C0&VV-4HRL@KXbIsm7D3J2I%o-k6pb+8R-XP;>6`<?XcPE?Ks?nlG&CE+%NfF(R3*kgJa*-b<5aHS^CQYK`m7qo*D3ht>cNJ8B9A>~32cz(rxMAwBqDopj>-Go7Yb}bwf1co2oEoa_-)96^OJo}42J<Yb-;FSRN)nXV>4n5YZv16l)w(_V^4zyBo1G*zcMVvIv}*Of#!%$*gM7aXOlbU7X1%Kb$0Gj7oymQ>Bt(qk#nK{{4$xTJW_ATmC^?GoonEgr&2`7Nx?C^dH~dqKghHkfw)n1J80dANM}W?gmu-cK(lq7H{#bfg)A|f^p@VPA9^RMAXpa7WK@(9Yh32Xy!`61UH4_i4z<l8Yq#{et#~W+~QLTa<%GSU9$>>TowTuctxEYTX(w_TI@vum?=c|Ws(mgRr@0>FTfK)wR#KXs$$W!ki4%b)yBDCaEc)YnrKJh)hK(nQO3ayGSq_`o;=KD`{#ZFe~000"),3,None,[{"id":33}]);g=[];c=[[],[],[]]
 for i in range(288):
  d=D[i::288];p=(2157812+int.from_bytes(d[:3],"little"))/190464.*((458+d[3])/2.**37);t=exp(-186.);m=1.-t;v=0.
  for k in range(1,192):
   t*=186./k
   if t>1e-15:v+=t*.25*sum(1.-exp(-k*q*p)for q in F)
   m-=t
  v+=max(0.,m)*.25*sum(1.-exp(-192.*q*p)for q in F);g.append(v);c[i//96].append(v)
 L=log(200.);n=[min(x)for x in c];a=sum(g)/288.;b=sum((x-a)**2 for x in g)/287.
 return 0.9841369898850132*min(g)-8e-5,0.9423161916722436*sum(n)/3.-8e-5,max(0.,a-sqrt(2.*b*L/288)-7.*L/(3.*287))-8e-5,min(0.9531618832347876*x-8e-5 for x in n)
def run(b,n=32768,d=128):
 o=[[],[],[]];H=T=0
 for i in range(n):
  s=G(int.from_bytes(hashlib.sha256(b+b"H6-f9fe-fresh"+i.to_bytes(8,"big")).digest()[:8],"big"));u=[next(s)&M for _ in range(6)]
  a=(u[0]&0x0542E92A|0xF2BC12C4,u[1]&0xDDEBFDBF,u[2]&0xAF56C96B,u[3]&0xDFFBFDFF,u[4]|0x40000200,u[5])
  l=(0xBE7EF372,a[0],a[1]|0x02000040,a[5],0xA557D53A,a[2]|0x40A01284,a[3]|0x20040200,(a[4]+0x7FFFFE00)&M)
  r=(0xBE7EF372,a[0],a[1]|0x20140200,a[5]^B,0xA557D53A,a[2]|0x40A83084,a[3],a[4])
  z=next(s)&M;l=P(*l,z);r=P(*r,z);T+=(l[0]-r[0])&M!=B or l[4]!=r[4];h=0
  for _ in range(d):
   w=next(s)>>32&M;h+=(s1(w+B&M)-s1(w))&M==0xFFE05000
  o[i%3].append(h/d);H+=h
 N=n*d;q=H/N;e=max(0.,q-2.326348*sqrt(q*(1-q)/N));m=[sum(x)/len(x)for x in o];v=[sum((y-m[i])**2 for y in o[i])/(len(o[i])-1)for i in range(3)];g=sum(m)/3
 f=(sum(len(o[i])*(m[i]-g)**2 for i in range(3))/2)/max(sum((len(o[i])-1)*v[i]for i in range(3))/(n-3),1e-12);a=Q(min(.125,e));c=Q(.125)
 return dict(zip("regen_cores live_f27_draws live_f27_rate live_f27_lcb99 total_r19_fails live_anova_F fresh_p_os99_288 fresh_p_os99_strat fresh_p_eb99_bg1 fresh_coh_min_p_os99 ctrl_p_os99_288_at_0p125 ctrl_p_os99_strat_at_0p125 fresh_ge_039 complete".split(),[round(x,6)for x in(n,N,q,e,T,f,a[0],a[1],a[2],a[3],c[0],c[1],int(min(a[0],a[1],a[3])>=.39 and T==0 and f<6.),1)]))
t=json.loads(sys.stdin.read()).get("trials",[]);o=t and run(bytes.fromhex(str(t[0]["seed"])))
print(json.dumps({"schema_version":1,"trials":[{"trial":(i:=int(x.get("trial",0))),"message_a_hex":None,"message_b_hex":None,"observations":o if i==0 else{"complete":1}}for x in t]},separators=(",",":")))
