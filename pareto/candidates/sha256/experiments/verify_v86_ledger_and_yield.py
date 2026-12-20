"""Double-Claw v8.6 (E8-SUPER #2, all 32,768 W[11] items): exact-Decimal gate-ledger recomputation, 30-SW raw yield LCBs, G_WIN / time_log2, ADV tape SHA-256, and branch-free outer-loop identities."""
from decimal import Decimal,ROUND_CEILING,getcontext
import hashlib,json,math,sys
getcontext().prec=80
N_TGT,D_DEN,H_WIN=67133,59073,16
CAPS={1:{"and":1,"or":1,"xor":1,"select":3},8:{"add":34,"and":8,"equal":15,"or":8,"subtract":34,"unsigned_compare":29,"xor":8},16:{"add":74,"and":16,"equal":31,"or":16,"subtract":74,"xor":16},32:{"add":154,"and":32,"ctz":137,"equal":63,"not_equal":63,"or":32,"select":96,"subtract":154,"unsigned_compare":125,"xor":32},64:{"add":314,"and":64,"not_equal":127,"or":64,"select":192,"unsigned_compare":253,"xor":64}}
PRIM=[[1,"and",3961592309],[1,"or",5553699100],[1,"select",37082503],[1,"xor",11240390736],[8,"add",4947826],[8,"and",200017532],[8,"equal",393216],[8,"or",7692921],[8,"subtract",2940752],[8,"unsigned_compare",983040],[8,"xor",729072364],[16,"add",2668304],[16,"and",97024000],[16,"equal",143594],[16,"or",29065632],[16,"subtract",143594],[16,"xor",306975500],[32,"add",43039480],[32,"and",111537408],[32,"ctz",1595840],[32,"equal",3905375],[32,"not_equal",8800],[32,"or",25331928],[32,"select",31272511],[32,"subtract",29130466],[32,"unsigned_compare",267133],[32,"xor",373235388],[64,"add",4],[64,"and",166677292],[64,"not_equal",3],[64,"or",80505016],[64,"select",24578],[64,"unsigned_compare",7],[64,"xor",452021712]]
WEMUX,CFG1H,FRAME=6512458455,3468976305,267539716
B_WIN_CLAIM,B_PRE_ROWS=121747511126,233493495967862665607428864
P_TAIL_LOG2=Decimal("-73.276010")
LAM=-Decimal("0.61").ln()
G_WIN_SHIPPED=4958002756260636966
CLAIMED_TIME_LOG2="83.079912798927"
Z99,T99_DF29=Decimal("2.326348"),Decimal("2.462021")
SW_CLASS=[[665,685,125,112],[674,676,104,108],[684,628,122,94],[754,654,89,70],[707,678,94,119],[773,674,115,120],[686,683,100,103],[618,620,92,95],[693,657,84,71],[722,674,110,114],[691,616,102,83],[704,623,102,85],[682,640,112,112],[683,674,111,87],[680,646,99,100],[667,684,93,114],[715,648,105,111],[748,686,99,109],[661,633,100,93],[688,652,115,99],[649,644,106,85],[668,609,90,80],[763,698,103,88],[659,647,102,103],[622,582,122,98],[692,666,88,101],[740,695,87,101],[718,637,120,111],[752,693,93,95],[694,625,120,106]]
ADV=[684547143644749248,9221120514828990475,18013835560064646720,5950108431715411392,2309223184983392320,17361411473175347200,15913472033928802997,12936257810412077055,1231699588608083971,9162580591377616311,6086955816022441985,4524869731366549507,13255791576969397210,16574653660042690096,9038217255325806536,4904414350372583304,8808932346908843964,432908928662638015,12885908219552105392,15113477174864486272,6627385333900583299,11409636586881086464,0,0]
ADV176_SHA="e39051a269a2c5997a024d96aa64695124ad996fbb7be8d7c183a3df1823b2a8"
DW26_LIVE=((75,50,50),(43,24,24),(34,4,4),(34,6,6))
M64=(1<<64)-1
def ceil12(x): return x.quantize(Decimal("1e-12"),rounding=ROUND_CEILING)
def mean_sd(v):
 n=len(v);m=sum(v)/n;return m,math.sqrt(sum((x-m)**2 for x in v)/(n-1))
def trial0():
 prim=sum(CAPS[w][op]*c for w,op,c in PRIM)
 bwin=prim+WEMUX+CFG1H+FRAME+H_WIN*N_TGT
 w=[Decimal(t1)+Decimal(43)/75*c1+Decimal(34)/75*(c2+c0) for t1,c1,c2,c0 in SW_CLASS]
 n=len(w);wm=sum(w)/n;sd=(sum((x-wm)**2 for x in w)/(n-1)).sqrt();se=sd/Decimal(n).sqrt()
 lcb=wm-Z99*se
 lcb_t=wm-T99_DF29*se
 tot=[sum(r[i] for r in SW_CLASS) for i in range(4)]
 pv=(Decimal(tot[0])+(Decimal(43)/75)**2*tot[1]+(Decimal(34)/75)**2*(tot[2]+tot[3]))/n
 lcb_p=wm-Z99*(pv/n).sqrt()
 lcb_r=Decimal(lcb).quantize(Decimal("1e-6"))
 ptail=Decimal(2)**P_TAIL_LOG2
 def score(mu):
  g=(LAM/(mu*ptail)).to_integral_value(rounding=ROUND_CEILING)
  b=g*bwin+B_PRE_ROWS
  return g,ceil12((b/D_DEN).ln()/Decimal(2).ln())
 g1,t1=score(lcb_r)
 g2,t2=score(lcb_t.quantize(Decimal("1e-6")))
 g3,t3=score(lcb_p.quantize(Decimal("1e-6")))
 # Row-26 class-weight consistency (Poisson z against the exact class weights, T1 class as the unit)
 rate=Decimal(DW26_LIVE[0][1])/tot[0]
 cls_tot=(tot[0],tot[1],tot[2],tot[3])
 exp=[float(rate)*(DW26_LIVE[i][0]/75.0)*cls_tot[i] for i in range(4)]
 obs=[DW26_LIVE[i][1] for i in range(4)]
 chi=sum((obs[i]-exp[i])**2/exp[i] for i in range(1,4))
 Lg=Decimal(200).ln();mp=wm-(2*sd*sd*Lg/n).sqrt()-7*2200*Lg/(3*(n-1))
 u64=[x&M64 for x in ADV]
 raw=b"".join(x.to_bytes(8,"little") for x in u64)[:176]
 sha=hashlib.sha256(raw).hexdigest()
 return {"prim_gates_sw":prim,"b_win_ok":int(bwin==B_WIN_CLAIM),"b_win":bwin,"w_hat_x1e6":int(wm*10**6),"w_lcb_z_x1e6":int(lcb_r*10**6),"w_lcb_t_x1e6":int(lcb_t*10**6),"w_lcb_pois_x1e6":int(lcb_p*10**6),"g_win_ok":int(g1==G_WIN_SHIPPED),"time_log2_ok":int(str(t1)==CLAIMED_TIME_LOG2),"time_log2_t99_x1e9":int(t2*10**9),"time_log2_pois_x1e9":int(t3*10**9),"raw_s17_total":sum(sum(r) for r in SW_CLASS),"row26_chi2_x1e3":int(chi*1000),"row26_dof":3,"mp_eb_lcb_x1e3":int(mp*1000),"adv_sha_ok":int(sha==ADV176_SHA),"all_ok":int(bwin==B_WIN_CLAIM and g1==G_WIN_SHIPPED and str(t1)==CLAIMED_TIME_LOG2 and sha==ADV176_SHA)}
def rng(seed):
 s=hashlib.shake_256(bytes.fromhex(seed)).digest(160);return [int.from_bytes(s[8*i:8*i+8],"little") for i in range(20)]
def add256(a,b):
 w=[];c=0
 for i in range(4):
  s=(a[i]+b[i])&M64;c0=int(s<a[i]);s2=(s+c)&M64;c1=int(s2<s);w.append(s2);c=c0|c1
 return w
def lt256(a,b):
 n=[int(a[i]!=b[i]) for i in range(4)];l=[int(a[i]<b[i]) for i in range(4)]
 r=l[0]
 for i in (1,2,3): r=l[i] if n[i] else r
 return r
def sel(c,a,b): return (b^((a^b)&(-c&M64)))&M64
def trial_n(seed):
 v=rng(seed);a=v[0:4];b=v[4:8];e=[(1<<64)-1-x for x in a]
 s=add256(a,b);ia=sum(x<<(64*i) for i,x in enumerate(a));ib=sum(x<<(64*i) for i,x in enumerate(b))
 add_ok=int(sum(x<<(64*i) for i,x in enumerate(s))==(ia+ib)&((1<<256)-1))
 carry_ok=int(sum(x<<(64*i) for i,x in enumerate(add256(a,e)))==(ia+sum(x<<(64*i) for i,x in enumerate(e)))&((1<<256)-1))
 lt_ok=int(lt256(a,b)==int(ia<ib) and lt256(a,a)==0 and lt256(b,a)==int(ib<ia))
 one_ok=int(sum(x<<(64*i) for i,x in enumerate(add256(a,[1,0,0,0])))==(ia+1)&((1<<256)-1))
 sel_ok=int(all(sel(c,v[8],v[9])==(v[8] if c else v[9]) for c in (0,1)))
 bits=[v[10+i]&1 for i in range(5)];lo=v[16]&0x1f;hi=v[17]&((1<<32)-1)
 packed=sum(bit<<i for i,bit in enumerate(bits))
 dis_ok=int(((hi<<5)|lo)==((hi<<5)+lo)==((hi<<5)^lo) and (packed|(1<<5))==(packed+(1<<5)))
 return {"add256_ok":add_ok,"add256_carry_chain_ok":carry_ok,"uorder256_lt_ok":lt_ok,"add256_inc_ok":one_ok,"select_ok":sel_ok,"disjoint_or_eq_add_xor_ok":dis_ok}
def main():
 req=json.loads(sys.stdin.read())
 tr=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":trial0() if int(it["trial"])==0 else trial_n(it["seed"])} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":tr},separators=(",",":"),sort_keys=True))
if __name__=="__main__": main()
