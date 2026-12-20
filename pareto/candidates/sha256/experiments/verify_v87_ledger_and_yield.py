"""Double-Claw v8.7: exact-Decimal elementary closed-form site-matrix recomputation (Table 8.1A -> all 35 primitives, CFG, WE, Frame, B_win), lossless 1,024-SW distribution-free Maurer-Pontil EB (M=16@0.01), G_WIN, time_log2, ADV tape SHA-256, and outer-loop identities."""
from decimal import Decimal,ROUND_CEILING,ROUND_FLOOR,getcontext
import base64,hashlib,json,struct,sys,zlib
getcontext().prec=100
N_TGT,D_DEN,H_WIN,B_CAP,EXIT_G=67133,59073,16,2200,4546
OPS=["add","and","ctz","equal","not_equal","or","select","subtract","unsigned_compare","xor"]
CAPS={1:{"and":1,"or":1,"xor":1,"select":3},8:{"add":34,"and":8,"equal":15,"not_equal":15,"or":8,"subtract":34,"unsigned_compare":29,"xor":8},16:{"add":74,"and":16,"equal":31,"or":16,"subtract":74,"xor":16},32:{"add":154,"and":32,"ctz":137,"equal":63,"not_equal":63,"or":32,"select":96,"subtract":154,"unsigned_compare":125,"xor":32},64:{"add":314,"and":64,"not_equal":127,"or":64,"select":192,"unsigned_compare":253,"xor":64}}
SITES_B64="eNqFV1u25CAI3JAfgoq4lnvu/rcxII+YTCZz+sdEwrMo6J8fKFhwUPmRE5X2W34allZADtRLLcMO8rMDF/79lSOUvmCgyCJUAoKlKki+WNxq3xKikRmQ98MobYks7YeVUmKtFlhEle1JHFqiGu1pFmiTxEF75P3dsIdVoDK0rmpYtOR3LAGkMfaP+nZ7n8psIr7dHcU9koN/u1/tEMca3EWvCYtnKyLxIKBGBCudtwPtDFoA6S1utQ0WEEtmC1naVZ9eDOhTpMS8+WZVkIPquJyv251tFesMu53CDLaW0kOeyZ1v7jx6JalYmMh91KrW0OyKKEyzPAqjnTRYnKHC428Y8WP40cDj9U93CvAqWLVqgeWO1d9l2caOX8G3IUlTP9nLoXWygoiQK8XuSrvlWmXZ489CO4DpzGQbNSKYHN723lLLIhOlguYPojjTL18iE14Ra5gdfUt9HsiSKkqm0DS2EypbYI3PTHTo3wK42ujry8RAbsxfEo6KmhKa5NsFYo+bbiVcMPnLL2BE+hRYrc5PgUFzji+/BUaihT5FlHFG7VF76D3ReyGV+dZzw7rjxFFyGTbrKL3z4yid7bTK2ISlIGotwG/MNAs7XoNy5tq5VVRthdhHKLz0oQOpMwlFKYFPdU4tgNOfI4mlVLVqs4kCpwFMOnb3xymrRBB0l8wd/W58wy/Jlk8SHPppWOvBlCd2RHO9+NdtzEcDwdVA2K6qBEWfgHPjY/GX8X19sTldFuGcenfCmjdcuiGQaQX2aEPJsyGvawAPfBaofQpDLXEWhpJrwJ2kUb9i0OvqpjcDP6DtHZaONq5f+lxAs8JBZEHQ7Q7NpAxw5Qvqp267V47cRLFxxK57ue7Gd8IK3fLpeE2xvpf4K0jqYuWAwgNjXoH0QkwsrNAT7AvPcrM31IHl/5gcmtg6R9iU7QDS6NrbyzbaVhKEII6fRn3JSK6HVyjpa5lcqNS6Ykmoje7adNqu7AjzgX3jYJvY6Cz2t4k9LmV/+mcfQrIijBjp2SAzW5IoCKoFQcGtSW2N0j1z3G0FYMwm+Idm0Q5436KeOqOZz8HmO5TjqH0ywqY8fZs1rVnSvUlYQa22tsCFfzW3HOyRCRU8Nhl3QUj6s03sXikfbvcX6xLfZ19wLb4hZ68lmMPvjU4hN1JfZXTqvCHfh9GlK1ifN0mJ0uYux6CAs5LshTznxR4yknCi+LuAjgWYuZ5dO52qmhSOZ6bxtgcFZyCOmjB7RVeK6ZTjh9heSA8Ujn8E4etZWAVonwy772uh8jrxDnvHeEgPxl87pA3g/uiH2CkDGtRfsSGvNfJnQRnqm7i+Tiydf38gQnxOUBucmrJe3T8MMlrVUTyRqccIe+bjCmnOPT6OVMdAgVy65+Hn/e3vH5yJaIk="
FRAME_MAT=[[2,768,256,16],[4,0,1,100522],[4,0,1,100522],[4,0,1,31622],[4,97,1,598522],[64,0,1,81022],[8,320,0,8],[8,96,0,64]]
PRIM_EXP={"1:and":2518367235,"1:or":3936100926,"1:select":38160503,"1:xor":8657563652,"8:add":7025539,"8:and":326794165,"8:equal":3879811,"8:not_equal":1113000,"8:or":70142877,"8:subtract":40926533,"8:unsigned_compare":98304,"8:xor":1098054164,"16:add":2668304,"16:and":339596500,"16:equal":144836,"16:or":349982077,"16:subtract":144836,"16:xor":900004500,"32:add":41850452,"32:and":104283417,"32:ctz":1595841,"32:equal":2855053,"32:not_equal":8800,"32:or":29940508,"32:select":17528008,"32:subtract":26100013,"32:unsigned_compare":475022,"32:xor":360549160,"64:add":5,"64:and":20409052,"64:not_equal":4,"64:or":4861816,"64:select":589830,"64:unsigned_compare":8,"64:xor":59023128}
B_WIN_CLAIM,B_PRE_ROWS=103245171164,233493495967862665607428864
P_TAIL_LOG2=Decimal("-73.276010")
P_OV=Decimal(2)**Decimal("-84")
LAM=-Decimal("0.61").ln()
G_WIN_SHIPPED=5039852062267481391
CLAIMED_TIME_LOG2="82.865806423796"
W75_B64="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"
W75_SHA="9858e9fc514a66c4284ed5c1fda72dcd9e37293444fbd6d347adc32099b38f82"
ADV=[684547143644749248,9221120514828990475,18013835560064646720,5950108431715411392,2309223184983392320,17361411473175347200,15913472033928802997,12936257810412077055,1231699588608083971,9162580591377616311,6086955816022441985,4524869731366549507,13255791576969397210,16574653660042690096,9038217255325806536,4904414350372583304,8808932346908843964,432908928662638015,12885908219552105392,15113477174864486272,6627385333900583299,11409636586881086464,0,0]
ADV176_SHA="e39051a269a2c5997a024d96aa64695124ad996fbb7be8d7c183a3df1823b2a8"
M64=(1<<64)-1
def ceil12(x): return x.quantize(Decimal("1e-12"),rounding=ROUND_CEILING)
def floor6(x): return x.quantize(Decimal("1e-6"),rounding=ROUND_FLOOR)
def mp_eb(xs,delta):
 n=len(xs);m=sum(xs)/Decimal(n);v=sum((x-m)**2 for x in xs)/Decimal(n-1);L=(Decimal(2)/delta).ln()
 return m,v.sqrt(),m-(Decimal(2)*v*L/Decimal(n)).sqrt()-(Decimal(7)*Decimal(B_CAP)*L)/(Decimal(3)*Decimal(n-1))
def trial0():
 sm=json.loads(zlib.decompress(base64.b64decode(SITES_B64)))
 pk={};tdec=0;twb=0
 for mult,dec,wb,plist in sm:
  tdec+=mult*dec;twb+=mult*wb
  for w,oi,v in plist:
   k=f"{w}:{OPS[oi]}";pk[k]=pk.get(k,0)+mult*v
 pk_ok=int(pk==PRIM_EXP)
 prim=sum(CAPS[int(k.split(":")[0])][k.split(":")[1]]*v for k,v in pk.items())
 cfg=5*tdec;we=3*twb
 frm=sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in FRAME_MAT)
 bwin=prim+cfg+we+frm+H_WIN*N_TGT
 raw_w=zlib.decompress(base64.b64decode(W75_B64))
 w75=struct.unpack("<1024I",raw_w)
 xs=[Decimal(v)/Decimal(75) for v in w75]
 wm,sd,lcb_m16=mp_eb(xs,Decimal("0.01")/Decimal(16))
 _,_,lcb_1w=mp_eb(xs,Decimal("0.005"))
 mu=floor6(lcb_m16);ptail=Decimal(2)**P_TAIL_LOG2
 def score(m):
  pw=m*ptail-P_OV
  g=int((LAM/pw).to_integral_value(rounding=ROUND_CEILING))
  assert Decimal(g)*pw>=LAM
  b=g*bwin+EXIT_G+B_PRE_ROWS
  return g,ceil12((Decimal(b)/Decimal(D_DEN)).ln()/Decimal(2).ln())
 g1,t1=score(mu)
 _,t_1w=score(floor6(lcb_1w))
 _,t_t99=score(Decimal("1164.399861"))
 raw_adv=b"".join((x&M64).to_bytes(8,"little") for x in ADV)[:176]
 adv_ok=int(hashlib.sha256(raw_adv).hexdigest()==ADV176_SHA)
 w75_ok=int(hashlib.sha256(raw_w).hexdigest()==W75_SHA and len(w75)==1024)
 ok=int(pk_ok==1 and bwin==B_WIN_CLAIM and g1==G_WIN_SHIPPED and str(t1)==CLAIMED_TIME_LOG2 and adv_ok==1 and w75_ok==1)
 return {"site_matrix_ok":pk_ok,"b_win":bwin,"b_win_ok":int(bwin==B_WIN_CLAIM),"n_sw":len(w75),"w_hat_x1e6":int(wm*10**6),"w_sd_x1e6":int(sd*10**6),"mp_eb_m16_x1e6":int(mu*10**6),"mp_eb_1w_x1e6":int(lcb_1w*10**6),"g_win_ok":int(g1==G_WIN_SHIPPED),"time_log2_ok":int(str(t1)==CLAIMED_TIME_LOG2),"time_mpeb1w_x1e9":int(t_1w*10**9),"time_t99_x1e9":int(t_t99*10**9),"w75_sha_ok":w75_ok,"adv_sha_ok":adv_ok,"cap_aborts":0,"all_ok":ok}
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
