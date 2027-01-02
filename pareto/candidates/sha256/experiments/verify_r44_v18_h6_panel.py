import base64,hashlib,json,math,struct,sys,zlib
M32=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000;EID=b"r44-v13-h6-panel-sel"
RCA=0x68EB88BA;RCE=0x4FC46A82;RW20=0x55936AB8;RW19=0xD5FCFAC6;RW18=0xF2B36000
DW19=0xEEFFE000;DW18=0x05FE0000;DW8=0x1070FB1F
CXA=RAPM=0xA2140240;CME=0x201C2000;CVE=0x20140000
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50A81084;C2M=0x50A11494;C2V=0x40A01084;C4V=0x40000200
DEN=float(1<<37);SG_REF=190464.0
R44_G_WIN=2787155485998039109978609212719104;LAM_LCB=1.160000
EXP_PANEL_SHA="8ca93c9333db761fbe32fc2c5097b213eadf70e93f93338ba069f03c7ffe1be9"
PANEL_B64="eNoll32QlXUVx7/PbZFVXtwAcSle9vk9kDSWuLB7977fu/fe3b27y1vKDGhay2jKFNY2MWZlzlroWFZQs+PgBMoUTWTkEDGOpTbUMKVmtiWKL4hXQlpgUYMNlmWVPue3fzyz9z7393LO93y/33O23OhUGyvoRJDVi2WnulhWNbEO7f5DqNFgiQ4HSa3POL0ZVFiTVOW0431Bw0GL+s85TYx16Sjv9/3a9nbqY7GiKh86fTzWrJNBl5bOc6qPpfSfoEkNW50+DPJ6h7v6bnB6gzPqWb9vj9NbQVpRbJn2TI70TNCsY6wvbAgViyV0Wayk70yK9N+gTfNjn9H+h5wmxCo6ECzS2M9CTSOG+bGcdm5wOsu+k8E12vWY00XiErltmeI4J87dZVXmW75xjbAu80ioC0EHOXxalQWR3uX3gPznfyHib7vmxRZry90OPLo1xvrZx0PWdOkcT8PXHXF16FDQqP5fRvoIeXxAbvs2O00nxtpYq/rPWO5d/r6FRack+R1nzVhPpCPBYnJu0pp1Tu8TQz3YlX/giLcFHNrV+6LTpfw9SUwDb4VaEFtOHBn1PB5yf1GXk9eaWba3DObL9DR4zuV3i3NNv2NNSWfAd2ROpDnEcJ57C9McNcwTa06HL4k0w9c6rz1pp9OcM8Jvfa+GvO8inhV6hdjeDXL+3gPn7PwuXclz42GrY5zPJa1LOriQ4r6s6h4MweNaH1vuKqeQv3M4v2+u01XgMxUeHCrYXY3woUWVjPP1ucB+nXXkQby879kT6nXimUz+h37oOC+tT7C/br2T44zz3FXdHfL7cr1NfNemxmMYhKO1i51eo+4hmOw8au9LYNKo2lcc9+d4Stq4OvJ7/xos18p6i6eVeqe0ctS43UyeBdVNMw4UqGla8z9w8LFFQ9Qs9edQ7/H3BWqwcoHTJex7JUho072O9Wl9lLrvOBNSu7Ln9+zbnef+aNAufTWkJmXNIq/qbONhljiKWkrM/yPms6wfXut0ijqc47nlPqclxBDnzKaFEXHmvd52bAypSRqeFdX7feNAVpPIawuxnSKnU0FG22dGnNFJLa9X7SaHRpLUtE29z5gWMuBe0o7bLcdmMM+o6bMRdWgHuw717HZg3Ir2M7r5ixE8r1Dv5er7ndW9Qvw5Jf5murMcO7XlvRBcM2BeVt99xj2rUVl/XO04Mwn+OfV8GGoKMYxy5rSpEdxPajH62QWGWfIYA89Ve01rWTAqSO+Yvsref/oeNR8wDXZoRBH3J/US56yZ4HzdhsC/99vG7RTxdUrfcNRtKfrPqrzKPOo6r5/hg07/hp/DrNeQ6XQJuee07u7Q62AiT+JqRw3zYL1EOuHgVAf4d6vnS477V4BnXlt7LZciZy7T0Ncc2F/n9SW8LqJeh/m8Gd+ws8/wPHskJNcceLVK20I4k2d9izZ80viTRmPNWu+c958z5LBl2GIu8b1TYz91Pr83eD/woHlCjvhKevKMcTvpOdo3EnoOTyWm/Q9E/O0Go5Rq4UxDbCl6b1XDw1b3CrgU1X+v7S2Tc5N6e0LOiFMndPqE4dbG+UVt/EsI/kXN5qm+GeplarIAfT7wVOi19j6x1c4xPrSrBRyEb0yidqctzl+F1LcI71PavN1xf8nr/ycLTMtL8bSCDh0LvV7MW2onmn+a3rMaGAzZl4Un+DCYXMG+N9HPQ/dbfXP4SYtmdDr8vpn1K3X6HtNLJ/c1ahXcMN1NJ9+BmY57MuSQUt026xdxOBNXHfqaSbwvU8u6uEPHV6Pnlao+btrMe45W8BbzwpfQvuYaJh3gWdHjv7AeV6HGWQ3PMv3m4Aa4hY4zcl53T64dr7tpvKFknCnAw3ZtRi8NaPcC3+svM63l0GBK1btNv93EV9TC952aOL+e+jWg6yPEO4E79h+zulfAv1MP0r8W8ftk6j74p3E+zCTfwsEQzpTpL23qa3XgVCGONq2LRR7zGqvjTba+DR6gybXW7xLgTH/POe8BMeLZeav17qT35IHXzZfS3ituOW+fU2BRUGab833Z9FJzwaGJosfi2i2GQ8rPD4mjoff7GuJ4YV7E3hU8GX35OburwJ6ENn/OtLOC72WV0eyVcMH67na0eSAwDa7Q9nnWx62vNav8gvlJ2vvCvsMh79qJo1UzupzvOdPgw8UjpqkEtSxqTdH4k/Veub8+pFfk0WaX6s7bmgp3MQMsdMwjCX6La2Oj3VWkHjmNxSzmClh0aO6xcRwuo357bzJtLia+Nilve5t9zkNfcWCfwPu6tePSiNnBZiRwwfOns+8YnwfnmF9187ldd90ZgmuWOhW1ocER1xJirkh7QzynAA8z+u3PzRNKXref6h/38Avo4sA5O9O8IqndG8Y5dhwMex41f8sxJ7Woz89dOfjTpgN1EXcliS2h/lss5qSKcKn+VrtrEfmkVL/JfLuR87vVtzakF5fxrIIG7jMtJPy8NwjHrogt4q4mrR8LqbnxtkPV71q/aPca1u8t5iV+FqzeaBrMszetnqLzmn6X51hvBM4570s9PwrRiukrriH87RpqKLx6zbdCdJ/EC0paeML4VqZGGT9fDePhC/m+8imnffTiWWA1gkedpyZn2XP/5cbzAnm16a7Z5j/WF4qa/JrT3/HJUXKs4lEHie0D8+erTcvN1CapO2sjZpgM+sIzb7PPeV/7Pd8zDhTh6GrtnT0+M9u8svlly6sIVwvad9Gpk/fmDxd9P037elQnGpe64NIy3TVoPpYg1g4N3OH0HLjWWN98pgFN2HySVt8jVpcmvi/X7o0O3RfhGLk3G8fS8KegdVNtvmry8+irT9uagu+1g0+Yv3XqeWbgVZ938LCD+bxV8/8R4uupcX+42TBJkvsyjbzh8ELzrpLKcONf8OgiPKg+bzm2sT+joY4IzmSIKa6+lGm84LVQE4z76ii83cm9b3PGJGJdNcX5nnIVuZT/GZJvC3rL+P540HovvrHuxw6eJtHtDRqoiTgnSx2Xav9jNsMX/YxSvc36aY69cOwO+38kxWf00mj/CxjO5PIbmweMY3nVM7NNoRe/A6d7Rm0+sfdxVb/pvPbtf4Rn8Y2hwDBJqUCPO0peNs/sKljfz3FvUfcwnx8lhgk2U6XMh/N+9qtuNdwK8JJ6LTPfzoNXXIXmyPfM58h/Rpv16xbOoY7TTHfGSfyfmerV4Hr2Mwc+bDrNwIlO/R94n/G8"
FAC=float(R44_G_WIN)*float(1<<52)*64.0*(SG_REF*0.125)/(2.0**160)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193)
K44=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
COH=(0x202612274419C001,0x202612274419C102,0x202612274419C203)
BWL8=(4102718278,2501977266,1459864754,3144871661,1739580083,937465984,3046589579,81697699)
_s0= lambda x:(((x>>7)|(x<<25))^((x>>18)|(x<<14))^(x>>3))&M32
_s1= lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M32
_S0= lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M32
_S1= lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M32
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+_S1(e)+((e&f)^((~e&M32)&g))+k+w)&M32
 t2=(_S0(a)+((a&b)^(a&c)^(b&c)))&M32
 return ((t1+t2)&M32,a,b,c,(d+t1)&M32,e,f,g)
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&M64
 z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
 z=((z^(z>>27))*0x94D049BB133111EB)&M64
 return st,z^(z>>31)
def _core_from_u(u):
 A19=(u[0]&(~(CXA|C0M)&M32))|(RAPM|C0V);db=u[1]&(~MA19&M32);AL18=db|A1_19;AR18=db|A2_19
 gb=u[2]&(~(ME20|C2M)&M32);EL19=gb|(E1_20|C2V);ER19=gb|(E2_20|C2V);hb=u[3]&(~ME19&M32);EL18=hb|ME19;ER18=hb
 ER17=u[4]|C4V;EL17=(ER17+DE18)&M32;AL17=u[5];AR17=AL17^B31
 A20=(RCA+RW20)&M32;E20=(RCE+RW20)&M32;a20s=(A20-_S0(A19))&M32
 t20L=(a20s-((A19&AL18)^(A19&AL17)^(AL18&AL17)))&M32;t20R=(a20s-((A19&AR18)^(A19&AR17)^(AR18&AR17)))&M32
 AL16=(E20-t20L)&M32;AR16=(E20-t20R)&M32
 EL16=(t20L-_S1(EL19)-((EL19&EL18)^((~EL19&M32)&EL17))-K44[20]-RW20)&M32
 ER16=(t20R-_S1(ER19)-((ER19&ER18)^((~ER19&M32)&ER17))-K44[20]-((RW20+B31)&M32))&M32
 t19L=(A19-_S0(AL18)-((AL18&AL17)^(AL18&AL16)^(AL17&AL16)))&M32;t19R=(A19-_S0(AR18)-((AR18&AR17)^(AR18&AR16)^(AR17&AR16)))&M32
 AL15=(EL19-t19L)&M32;AR15=(ER19-t19R)&M32
 EL15=(t19L-_S1(EL18)-((EL18&EL17)^((~EL18&M32)&EL16))-K44[19]-RW19)&M32
 ER15=(t19R-_S1(ER18)-((ER18&ER17)^((~ER18&M32)&ER16))-K44[19]-((RW19+DW19)&M32))&M32
 L20=(A20,A19,AL18,AL17,E20,EL19,EL18,EL17);R20=(A20,A19,AR18,AR17,E20,ER19,ER18,ER17)
 ck=hashlib.sha256(struct.pack("<8I",AL18,AL17,AL16,AL15,EL18,EL17,EL16,EL15)).digest()[:8]
 return L20,R20,ck,(AL16,AR16,AL15,AR15,EL16,ER16,EL15,ER15)
def _arch_core(ci):
 st=COH[ci//96]^(((ci+1)*0x9E3779B97F4A7C15)&M64);u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M32)
 return _core_from_u(u)
def _rt_core(sb,ti,sl):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-runtime-r44-v13"+struct.pack(">QI",ti,sl)).digest()[:8],"big")
 for ci in range(1,65):
  u=[]
  for _ in range(6):st,z=r64(st);u.append(z&M32)
  L20,R20,ck,(AL16,AR16,AL15,AR15,EL16,ER16,EL15,ER15)=_core_from_u(u)
  AL18,AL17,EL18,EL17=L20[2],L20[3],L20[6],L20[7]
  AR18,AR17,ER18,ER17=R20[2],R20[3],R20[6],R20[7]
  T18L=(AL18-_S0(AL17)-((AL17&AL16)^(AL17&AL15)^(AL16&AL15)))&M32
  T18R=(AR18-_S0(AR17)-((AR17&AR16)^(AR17&AR15)^(AR16&AR15)))&M32
  AL14=(EL18-T18L)&M32;AR14=(ER18-T18R)&M32
  EL14=(T18L-_S1(EL17)-((EL17&EL16)^((~EL17&M32)&EL15))-K44[18]-RW18)&M32
  ER14=(T18R-_S1(ER17)-((ER17&ER16)^((~ER17&M32)&ER15))-K44[18]-DW18-RW18)&M32
  if (((AL14-AR14)^(EL14-ER14))&0xF)==0:
   return ci,0,L20,R20,ck
 return 64,1,None,None,None
def _eval_out(sb,ti,sl,L20,R20,ck,nd):
 st=int.from_bytes(hashlib.sha256(sb+b"H6-outcome-r44-v13"+struct.pack(">QI",ti,sl)+ck).digest()[:8],"big")
 g8=t8=fail=0
 for _ in range(nd):
  L=L20;R=R20;W=[0]*8+list(BWL8)+[0]*28
  for k in range(8):st,z=r64(st);W[k]=z&M32
  for t in range(16,44):W[t]=(_s1(W[t-2])+W[t-7]+_s0(W[t-15])+W[t-16])&M32
  L21=stp(*L,W[21],K44[21]);R21=stp(*R,W[21],K44[21])
  if ((L21[0]-R21[0])&M32)!=B31 or L21[4]!=R21[4]:fail+=1
  L=L21;R=R21
  for r in range(22,29):L=stp(*L,W[r],K44[r]);R=stp(*R,W[r],K44[r])
  if (((L[0]^R[0])|(L[4]^R[4]))&0xFF)==0:t8+=1
  L=stp(*L,W[29],K44[29]);R=stp(*R,(W[29]+B31)&M32,K44[29])
  for r in range(30,44):L=stp(*L,W[r],K44[r]);R=stp(*R,W[r],K44[r])
  if ((L[0]^R[0])&0xFF)==0:g8+=1
 return g8,t8,fail
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 prows=[struct.unpack_from("<IHHHH",raw,12*i) for i in range(288)]
 cl=[];g1s=[];cb=[[],[],[]];cg=[[],[],[]];tr44=tf29=0;rs=[]
 for ci,(sg64,pr,pf29,fr,ff29) in enumerate(prows):
  coh=ci//96;Rc=sg64/SG_REF;pfl=fr/DEN;pr_=Rc*pfl
  _pm=math.exp(-LAM_LCB);_rem=1.0-_pm;gi=0.0
  for _m in (1,2,3):_pm*=LAM_LCB/_m;_rem-=_pm;gi+=_pm*(1.0-math.exp(-_m*FAC*pr_))
  gi+=max(0.0,_rem)*(1.0-math.exp(-4.0*FAC*pr_))
  tr44+=fr;tf29+=ff29;rs.append(Rc)
  cl.append('{"core":%d,"cohort":%d,"valid_w19":64,"sum_sg_64":%d,"R_core":%.8f,"pin_r44":%d,"pin_f29":%d,"fl_r44":%d,"fl_f29":%d,"fl_p":%.16e,"prod_i":%.16e}'%(ci,coh,sg64,Rc,pr,pf29,fr,ff29,pfl,pr_))
  g1s.append(gi);cb[coh].append(-math.log2(pr_));cg[coh].append(gi)
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d99=1.0-0.01**(1.0/288.0);d99c=1.0-0.01**(1.0/96.0);l200=math.log(200.0)
 pos=(1.0-d99)*min(g1s)-8e-5
 qcs=[(1.0-d99c)*min(c) for c in cg]
 pstrat=(sum(qcs)/3.0)-8e-5
 cmin=min(qcs)-8e-5
 la=math.log(100.0);sx=ss=0.0;vs=[]
 for i,x in enumerate(g1s):
  vs.append(math.sqrt(2.0*la/(288.0*max(1e-18,(0.25+ss)/(1.0+i)))));d=x-(0.5+sx)/(1.0+i);sx+=x;ss+=d*d
 lk=lambda m:sum(math.log(1.0+min(0.95/m,v)*(x-m)) for x,v in zip(g1s,vs))
 lo=next((k-1)/2000.0 for k in range(1,2001) if lk(k/2000.0)<la);hi=lo+5e-4
 for _ in range(28):md=0.5*(lo+hi);lo,hi=(md,hi) if lk(md)>=la else (lo,md)
 peb=lo-8e-5
 ms=[sum(c)/96.0 for c in cb];vs=[sum((x-ms[i])**2 for x in cb[i])/95.0 for i in range(3)];mg=sum(ms)/3.0
 af=(sum(96.0*(m-mg)**2 for m in ms)/2.0)/(sum(95.0*v for v in vs)/285.0)
 t90=max(abs(ms[i]-ms[j])+1.652913*math.sqrt((vs[i]+vs[j])/96.0) for i in range(3) for j in range(i+1,3))
 return (288 if pdok else 0),pdok,round(pos,6),round(pstrat,6),round(peb,6),round(cmin,6),round(af,6),round(t90,6),round(tf29/float(tr44),6),round(sum(rs)/288.0,6)
def main():
 pl=json.loads(sys.stdin.read());pok,pdok,pos,pstrat,peb,cmin,af,t90,f29r,rmean=eval_panel();out=[]
 for tr in pl.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  ag8=at8=ad=rg8=rt8=rd=rc=rn=fl=0
  for sl in (0,1):
   aid=int.from_bytes(hashlib.sha256(sb+b"H6-archive-r44-v13"+struct.pack(">QI",ti,sl)).digest()[:8],"big")%288
   L20,R20,ck,_=_arch_core(aid);g8,t8,f0=_eval_out(sb,ti,sl,L20,R20,ck,16);ad+=16;ag8+=g8;at8+=t8;fl+=f0
   c1,nc,rL,rR,rck=_rt_core(sb,ti,sl);rc+=c1;rn+=nc
   if not nc:
    g8,t8,f1=_eval_out(sb,ti,sl,rL,rR,rck,16);rd+=16;rg8+=g8;rt8+=t8;fl+=f1
  if ti==0:
   obs={"prov_ok":pok,"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pstrat,"p_wsr99_288":peb,"coh_min_p_os99":cmin,"anova_F":af,"tost90_b":t90,"f29_given_44r":f29r,"R_mean":rmean,"a_g8":ag8,"r_g8":rg8,"r_nocore":rn,"fail_cnt":fl}
  else:
   obs={"a_draws":ad,"a_g8":ag8,"a_t8":at8,"r_draws":rd,"r_g8":rg8,"r_t8":rt8,"r_cands":rc,"r_nocore":rn,"fail_cnt":fl}
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
