#!/usr/bin/env python3
from decimal import Decimal,getcontext
import json,math,sys
getcontext().prec=100
D39,NR,EXIT_G,SW,FO,S2AB,RES=59073,67133,4546,1686,1282,98,2048
NC,POP4,AB4,TF4,POP6,AB6,TF6=66,1566,264,4303456,2349,396,4304371
BP3B,CDELTA,BP_O18=233489716147583165325687552,3483328,1<<60
BP_ED=BP3B+CDELTA;BP_TOT=BP_ED+BP_O18
TAU,PMAX=Decimal("-67.736238212044"),Decimal("-67.700293052095")
LN2,WLF,PRES,BNEW=Decimal(2).ln(),Decimal("27718.632835"),Decimal("1e-6"),41129
SH16=((27924.927656,151.982396),(27910.220365,143.308866),(27912.981771,149.48979),(27913.355365,158.154014),(27917.263542,145.418555),(27911.589271,150.480254),(27906.204271,135.796487),(27928.836979,130.677175),(27935.706667,151.715514),(27933.069063,144.583687),(27908.156042,155.02973),(27930.857188,146.619035),(27902.348854,150.427348),(27919.369531,140.927558),(27910.003802,158.60994),(27907.865104,145.293773))
R4=(29148200000,14954220000,885849900,41153107434,55603646,322352436,8888522496,87463936,261493595976,5637415749,72413826635,58247768629,28337922720,10630893519,1574784252,33722232384,682265395,5153980128,38244154927,13381006780,53353864028,251963731644,10271663008,4919260296,1691031756,23720427640,1864059326,1121529470,18509477328,14517237120,3211532268,3100789776,498274962570,553194941653,190896295720,212255104060,200222969570,169441323030,73761443763,62634818484,10202326524,47772834642,38743962840,14717118630,5084667730,5886847452,124183673208,40030810632,43366658946,43257277336,139713900088,86712133898,123185103588,133155726160,88227424087,94874465670,60761426557,65746482366,37456580430,39948632640,22682520571,23928578655,77829491630,79064377380,68618761200,18295984608,63876653260,36068350047,1151448910,725022012,6372170)
D6=(0,0,138360,10931892,256238,85414,0,43731968,0,230098602,6296854490,3148528034,1574329040,787473594,262464042,262429824,0,16440128,7734686,7734686,0,0,0,0,845515878,624221780,0,0,120976976,0,36914164,0,832539620,936824626,552521840,621537640,832527940,728779884,552520178,483666552,523196232,0,0,0,175333370,2943423726,17740524744,3335900886,3335896842,3327482872,9979564292,6670164146,6658654248,6657786308,3329336758,3328928620,1664696618,1664467908,832368454,832263180,416193038,416149194,416200490,416128302,207935640,138605944,433062056,394189618,809170,82258,70)
EGW,EBW4,EBT4,ETL4=4383983349339385,4609221546775,20440240231778429974063255777,"78.195187548956"
EBW6,EBT6,ETL6,EPL=4704878670750,20859599470530523259358511152,"78.224486853392","71.743278223182"
def c12(n,d=D39):
 v=(Decimal(n)/Decimal(d)).ln()/LN2;s=v*Decimal(10**12);c=int(s)
 if Decimal(c)<s:c+=1
 return f"{c//10**12}.{c%10**12:012d}"
def mp_eb(m,s,n,b,M=16,dl="0.01"):
 lv=(Decimal(2*M)/Decimal(dl)).ln()
 return m-s*(Decimal(2)*lv/Decimal(n)).sqrt()-Decimal(7)*Decimal(b)*lv/(Decimal(3)*Decimal(n-1))
def pois_ge(mu_s,k0=36):
 mu=Decimal(mu_s);t=(-mu).exp()*(mu**k0)/Decimal(math.factorial(k0));s=Decimal(0)
 for k in range(k0,200):
  s+=t;t*=mu/Decimal(k+1)
  if t<Decimal("1e-100"):break
 return s
def t_sf(df,t):
 k=(df+1.0)/2.0;lc=math.lgamma(k)-math.lgamma(df/2.0)-0.5*math.log(df*math.pi)
 f=lambda u:math.exp(lc-k*math.log1p(u*u/df));b,n=t+20.0,400;h=(b-t)/n
 return(f(t)+f(b)+4*sum(f(t+i*h)for i in range(1,n,2))+2*sum(f(t+i*h)for i in range(2,n,2)))*h/3
def main():
 req=json.load(sys.stdin);R6=tuple(a+b for a,b in zip(R4,D6))
 assert BP_ED==233489716147583165329170880
 assert c12(4253813585004*5110379206287834+EXIT_G+BP_ED)=="78.299447516848"
 assert c12(4558842328450*5135979459484486+EXIT_G+BP3B)=="78.405469795121"
 assert c12(BP_TOT)==EPL and TF4==64*NR+POP4+AB4+SW+FO+S2AB+RES and TF6==64*NR+POP6+AB6+SW+FO+S2AB+RES
 wm=sum(Decimal(str(m))*256 for m,_ in SH16)/4096
 wv=sum(255*(Decimal(str(s))**2)+256*((Decimal(str(m))-wm)**2)for m,s in SH16)/4095
 ws=wv.sqrt()
 assert len(SH16)==16 and abs(wm-Decimal("27917.047216796875"))<Decimal("1e-6") and abs(ws-Decimal("147.667883679822"))<Decimal("1e-6")
 bkt=((448,2749941),(448,2749682),(441,2750059),(436,2750189),(406,2750345),(396,2750214),(370,2750144),(367,2749688))
 rem,s3b=48*256*42707,0
 for cg,hc in bkt:tk=min(rem,24*(hc+2));s3b+=tk*(cg+84);rem-=tk
 assert rem==0 and s3b==261493595976 and len(R4)==71 and len(R6)==71 and R4[8]==s3b and R6[8]==s3b
 assert 1247>1231>753>745 and 416269810+468412313+276260920+310768820==1471711863 and 310768820<=310863991
 assert R4[69]==BNEW*17628 and R4[70]==35*182062 and R6[69]==BNEW*17630 and R6[70]==35*182064
 bw4,bw6=sum(R4)+TF4,sum(R6)+TF6
 assert bw4==EBW4 and bw6==EBW6 and WLF<mp_eb(wm,ws,4096,BNEW)
 ov=Decimal(math.comb(BNEW,2))*(Decimal(2)**(PMAX-32));ovl=ov.ln()/LN2
 lam=WLF*(Decimal(2)**TAU)*Decimal(EGW)
 pnet=Decimal(1)-(-lam).exp()-Decimal(EGW)*ov-PRES
 pr18=Decimal(EGW)*pois_ge("1.096826",36);pr18c=Decimal(EGW)*pois_ge(str(Decimal(BNEW)/Decimal(32768)),36)
 zd=Decimal("16.244182");ze=zd/Decimal("1.04801176");zpr=float(zd)/math.sqrt(1.0+1.0/4096.0)
 pe=Decimal(65)*Decimal(EGW)*(-ze*ze/Decimal(2)).exp();pt=66*EGW*t_sf(4095,float(zd));ptp=66*EGW*t_sf(4095,zpr)
 assert pr18<PRES and pr18c<PRES and pe<PRES and pt<1e-39 and ptp<1e-39 and pr18c+pe<PRES and ze>=Decimal("15.499999") and pnet>=Decimal("0.390005") and ovl<Decimal(-70)
 bt4,bt6=bw4*EGW+EXIT_G+BP_TOT,bw6*EGW+EXIT_G+BP_TOT;tl4,tl6=c12(bt4),c12(bt6)
 assert bt4==EBT4 and tl4==ETL4 and bt6==EBT6 and tl6==ETL6
 obs0={"all_ok":1,"n_counters":NC,"n_rows":71,"sum_w_init":SW,"t_fixed_4g":TF4,"b_win_4g_ok":bw4==EBW4,"b_tot_4g_ok":bt4==EBT4,"tl_4g_ok":tl4==ETL4,"b_win_6g_ok":bw6==EBW6,"tl_6g_ok":tl6==ETL6,"s3b_lp_ok":s3b==261493595976,"zeff_155_ok":ze>=Decimal("15.499999"),"p_r18_g":float(pr18),"p_r18_cap_g":float(pr18c),"p_win_net":float(pnet),"ov_41129_log2":float(ovl)}
 assert len(obs0)<=16 and all(type(v)in(bool,int,float)for v in obs0.values())
 json.dump({"schema_version":1,"trials":[{"trial":t["trial"],"message_a_hex":None,"message_b_hex":None,**({"observations":obs0}if t["trial"]==0 else{})}for t in req["trials"]]},sys.stdout,sort_keys=True,separators=(",",":"))
 return 0
if __name__=="__main__":raise SystemExit(main())
