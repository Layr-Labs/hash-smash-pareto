"""v9.4+ (Opt1f): 100-site ledger, 88-SW 5*SE LCB, H145 6-way CP P5a, B=5000 ov, G_WIN, ADV SHA-256."""
from decimal import Decimal as D,ROUND_CEILING as RC,ROUND_FLOOR as RF,getcontext as gc
import hashlib as hl,json,lzma,struct,sys
gc().prec=120
F=[{"id":lzma.FILTER_LZMA1,"lc":0,"lp":0,"pb":0}]
DB="$Vi[q`$dpMDOf!lC-LNVgK?,ska-q'd&8LJjg*])M/>q}CB:_9DH<C}3(s(%(k6|VyY#$P,LQNSgAX[LRiF6GI+/bVslZWCvM-~M><_CD:=!A<[i$}W2?-,1h1((K4bC?7xE@g]kjtSHOaNAZ(Nw{~KZc6KASgBqyYkv6PyX{DuH!gZ)5WI*Xs<b<Fjz_`PW[N{c{Qdc|}z'{`Y/YV]}2;EsZG,j|52jb8'di?hO-&~<6xYt!|BR>9&+6|^Yb&96k}F>0?sc5w,9G;UC^iD],{9(FiNe_h1G`Eol?/h@mv9pGVf8?F0^|EHnh-cXs5Hum|l0m[}*Qg>-Kh*EBgX)wk}/%?<SnYP$lSqFHQE7c7|KllKZijw}g)<g.*D_Kcl1`WAMKSLRq7BI>PFz#n[6`o-/+b*,Es.`%xb?Jot^Ri<Cxbyu9.jD65IQ?&Y*'T1UssBlX.TP&>V<Ng)f.1s/*##cc;i';hIdw~l9w]+t?!6;V%d]D1!8CA=7pc.RQOYf`=HA^ZPA_a/'b_G3h?f`1G^MSL$B<b>#k?j`0RSzVN,<Am[t<u4G~dcz@k|JX9~o]kWadL#X,/'0(.M6d,P!aImTu.#;h*jG#srjuP4<[1p&D{lFbGO1yG|._2V.5`WZ@$+*m]E=Xn6uw*+Nn<S&{}['MN./T6uArI@:rxC)T16||,/k^dX%C%S&<9qC?*dAi%h]xeUZ]!MP7&<eVJV?+>>w5D~O8VenncP^$eI]-I|d;1(|k^HixlrK75zn+;>cvVfU=HfMqa>o[NFJ]2Eb-@hTv52{puVe$O7kV3e'0D[,,n%w1T2?v,lG/%@2EUO{|BHvodI)R+kzfhODI&MVn?Fq_4D{GS_KJ9gm+WYvgkTY@4}Q0Lr+/.o|aF*ag!S$zV~-@Oi.t!kAT2'P'GjWwiZ;2<AUt-Bp-zB0kYp-st63PH'sv)M>uy/NzvUrv(V>+{'%F3(=9NQt9QLtYEK{Sg2~}b(#[nsN-Hj](L5J!y2Tiv7&CSKUS'HB0v-(3r}*+gB/Pr>%];c}jNLZe1i(z)sRci?%ZZ06-BtQhDz6$0bTGo35jM;qYJ+6RIBg:Ed90zZr=.TS%Il=y1oFEHT_OeX~K7m=Q?%Epu#(.;vLJ2sTkBqPp,}{(7yOmhwgR+_D[qoU!?tXPT4ZKx(5Mc9avy{wlTA3]Z7})2_^|b!mRJdL=&2h#B:CRkts%u|O|qG);i/h$q7D'8cB=3BY&[Ju.?r=Rno<E8F5ihK:Gbz&WKj|~lqyW*ct%=h}yP!G&pZ)G+~o$R$fUE(.:d{N#Q'wr0@Cro0}tS!z1cCngNmpLeCpA_N>q%C8nf{dI@&wI^Du:bgP3,F9Ir%**hHf0g'F&Rr-XMsyP@'jBvtaoKaYfX.y2M|jw.i/1?G1|EH293amtWsAJhCJOfk}Ju,%M9:Q+7ShuJ`A4eqi_p@%f+N7'4P]iQ|;757j2QXGq*4ueV&=mc<5_(diGvc:XLmCG3Nk>_r4$k@-Z6i~u{lCkRFwg0A&U+UAsxhKku.Mbf)vMx0Y$u5m*cyt}fuOG*)K(9wq_yD(%vD&WwF%;uRn|o_BS*/,^miF9+&M825Cth!;|n!rJ_n&}8I=i`]S154fAMji/#k0&|06cRp#-cql7]h'ao8)z)#j-(I/[W_Gir`2x2XwB><Nod}Zf-3w{zGhrmHYW0{NyZR']T[Vw0>w$fSlIpNB630E|rp1FDNb>Xa[~?!<Zj7Zp^WiFG4h#-G+S{wp~ep(Bp2%g/c<|yH[HvCi^:'^.ZXJ;2^r8L=9(3vefsHU/bA2V2DlFc5.L^I.i2MLH1P|zy-P!5OY@7szGj6`^=LIZ&b|<rpA2$-%:_0%ibyTOcBhaD.F_S5!;:rY&!1`(?5IVK0Oh9i>ddumrGn<OW@/%~=*<:J:CR'T9$F56,D{TLjZumsCv+fyA?;Y82ek#046!y|*IZp-WbAEG3@s-JafF`kAVuNtH(O6B[1)$%i0ojM%,`r}nY&{!j#}BKNq-4syn>nH&'Jy0:2dgz#j}4$+0ucuei7?'5=t5qQ'tUo}3B+E=UgPY;LUv$h&3rl%to%M/s!7ez8ow&qy"
RL,CL,ML,NSW,BWC,BPR,GW,CT=1700,1524,4795,88,129510303263,233489716147583165325687552,2088476713188410270,"81.922466287116"
TAU,M2L="73.184605","-25.829041"
PS="0be5c1b2dbe04d623c4d0e89fa6b39451f6f691407bede70bdfbe88d0e1d2c62"
WS="4f1754fd2d9b377f7cdcdf4baed604554c6be99d7230fb7b51a2954c23e22b08"
AS="e39051a269a2c5997a024d96aa64695124ad996fbb7be8d7c183a3df1823b2a8"
M2P={"m1b_n":524288,"m1b_tot":13157628,"m1b_var":"151.4432699","np":51721,"st":[[49457,33672543600640,587291],[2113,2886218022912,19155],[127,274877906944,464]]}
M32,M64=(1<<32)-1,(1<<64)-1
PI=D("3.1415926535897932384626433832795028841971693993751058209749445923")
def d92(s):
 n=0
 for ch in s: o=ord(ch);n=n*92+(o-33)-(o>34)-(o>92)
 return n.to_bytes(RL,"big")
def lf(m):
 dm=D(m);b=dm*dm.ln()-dm+(D(2)*PI*dm).ln()/2
 return b+D(1)/(12*dm+1),b+D(1)/(12*dm)
def cp_ok(n,k,dp,al):
 dq=1-dp;t=(lf(n)[1]-lf(k)[0]-lf(n-k)[0]+dp.ln()*k+dq.ln()*(n-k)).exp()*(1+D("1e-25"))
 pq=dp/dq;tm=tot=D(1);j=k
 for _ in range(400000):
  tm*=D(n-j)/D(j+1)*pq;tot+=tm;j+=1;rn=D(n-j)/D(j+1)*pq if j<n else D(0)
  if rn<1 and tm<D("1e-20")*tot: return t*(tot+tm*rn/(1-rn))*(1+D("1e-25"))<=al
 return False
def cp_lb(n,k,al):
 lo,hi=D(k)/D(n)*D("0.5"),D(k)/D(n)
 for _ in range(96):
  mid=(lo+hi)/2
  if cp_ok(n,k,mid,al): lo=mid
  else: hi=mid
 return lo
def t0():
 raw=d92(DB);dc=lzma.decompress(raw[:CL],format=lzma.FORMAT_RAW,filters=F)
 mb=json.loads(dc[:ML]);wb=dc[ML:];adv=raw[CL:]
 o,c,sm,fm=mb["o"],mb["c"],mb["s"],mb["f"];pk={};td=tw=0
 for m,dv,wbt,pl in sm:
  td+=m*dv;tw+=m*wbt
  for w,oi,v in pl: k=f"{w}:{o[oi]}";pk[k]=pk.get(k,0)+m*v
 po=int(hl.sha256(json.dumps(pk,sort_keys=True,separators=(",",":")).encode()).hexdigest()==PS)
 bw=sum(c[k.split(":")[0]][k.split(":")[1]]*v for k,v in pk.items())+5*td+3*tw+sum(nc*(3*(kf-1)*wa+(kf-1)*wr+3*kf) for kf,wa,wr,nc in fm)+16*67133
 w75=list(struct.unpack(f"<{NSW}I",wb))
 xs=[D(v)/75 for v in w75];wm=sum(xs)/D(NSW);wv=sum((x-wm)**2 for x in xs)/D(NSW-1);sd=wv.sqrt();se=sd/D(NSW).sqrt()
 mu=(wm-5*se).quantize(D("1e-6"),rounding=RF);ln2=D(2).ln()
 pm,pv=D(M2P["m1b_tot"])/D(M2P["m1b_n"]),D(M2P["m1b_var"]);L1=(D(2)/(D("0.005")/16)).ln()
 e1=((pm-(2*pv*L1/D(M2P["m1b_n"])).sqrt()-7*384*L1/(3*(D(M2P["m1b_n"])-1)))/(1<<35)).ln()/ln2
 al96=D("0.005")/96
 pm2=sum(cp_lb(M2P["np"],nf,al96)*cp_lb(ne,nh,al96) for nf,ne,nh in M2P["st"])
 m2l=(pm2.ln()/ln2).quantize(D("1e-6"),rounding=RF)
 tok=int(e1>=D("-30.355564") and str(m2l)==M2L and D("-17")+D("-30.355564")+m2l==D("-"+TAU))
 pt=(-D(TAU)*ln2).exp();ov=(-D("81.5")*ln2).exp();lm=-D("0.61").ln()
 ook=int(D(12497500)*(pt*pt+D(2)**(-32)*pt)+D(4831789056)*D(2)**(-256)<ov and D(1)-D(4999)*D(2)**(-17)-D(4999)/2*D(2)**(-32)>0)
 pw=mu*pt-ov;g1=int((lm/pw).to_integral_value(rounding=RC));assert D(g1)*pw>=lm
 t1=((D(g1*bw+4546+BPR)/59073).ln()/ln2).quantize(D("1e-12"),rounding=RC)
 ao=int(hl.sha256(adv).hexdigest()==AS)
 wo=int(hl.sha256(wb).hexdigest()==WS and len(w75)==NSW)
 ok=int(po and bw==BWC and tok and ook and g1==GW and str(t1)==CT and ao and wo)
 return {"site_matrix_ok":po,"b_win":bw,"b_win_ok":int(bw==BWC),"n_sw":NSW,"w_hat_x1e6":int(wm*10**6),"w_sd_x1e6":int(sd*10**6),"w_lcb_5se_x1e6":int(mu*10**6),"p5a_tail_ok":tok,"ov_bound_ok":ook,"g_win_ok":int(g1==GW),"time_log2_ok":int(str(t1)==CT),"w75_sha_ok":wo,"adv_sha_ok":ao,"cap_aborts":0,"all_ok":ok}
def a256(a,b):
 w=[];c=0
 for i in range(4): s=(a[i]+b[i])&M64;c0=int(s<a[i]);s2=(s+c)&M64;w.append(s2);c=c0|int(s2<s)
 return w
def l256(a,b):
 r=int(a[0]<b[0])
 for i in (1,2,3): r=int(a[i]<b[i]) if a[i]!=b[i] else r
 return r
def tn(sd):
 s=hl.shake_256(bytes.fromhex(sd)).digest(160);v=[int.from_bytes(s[8*i:8*i+8],"little") for i in range(20)]
 a,b=v[0:4],v[4:8];e=[(1<<64)-1-x for x in a];I=lambda u:sum(x<<(64*i) for i,x in enumerate(u));ia,ib=I(a),I(b);m=(1<<256)-1
 bs=[v[10+i]&1 for i in range(5)];lo,hi=v[16]&31,v[17]&M32;pk=sum(x<<i for i,x in enumerate(bs))
 return {"add256_ok":int(I(a256(a,b))==(ia+ib)&m),"add256_carry_chain_ok":int(I(a256(a,e))==(ia+I(e))&m),"uorder256_lt_ok":int(l256(a,b)==int(ia<ib) and l256(a,a)==0 and l256(b,a)==int(ib<ia)),"add256_inc_ok":int(I(a256(a,[1,0,0,0]))==(ia+1)&m),"select_ok":int(all(((v[9]^((v[8]^v[9])&(-c&M64)))&M64)==(v[8] if c else v[9]) for c in (0,1))),"disjoint_or_eq_add_xor_ok":int(((hi<<5)|lo)==((hi<<5)+lo)==((hi<<5)^lo) and (pk|32)==(pk+32))}
req=json.loads(sys.stdin.read())
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":t0() if int(it["trial"])==0 else tn(it["seed"])} for it in req["trials"]]},separators=(",",":"),sort_keys=True))
