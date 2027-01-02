import base64,hashlib,json,math,struct,sys,zlib
M=0xFFFFFFFF;M64=0xFFFFFFFFFFFFFFFF;B31=0x80000000
RCA=0x68EB88BA;RCE=0x4FC46A82;RW20=0x55936AB8;RW19=0xD5FCFAC6;RW18=0xF2B36000
DW19=0xEEFFE000;DW18=0x05FE0000;DW17=0x80CBC580;DW16=0x1E9A203E;DW8=0x14079FFC;W8B=0xC1088004;T9=0x6B2C9A84
CXA=RAPM=0xA2140240;CME=0x201C2000;CVE=0x20140000
MA19=0x22140240;A1_19=0x02000040;A2_19=0x20140200;ME20=0x00082200;E1_20=0x00000200;E2_20=0x00082000;ME19=0x20040200;DE18=0x7FFFFE00
C0M=0x58A91495;C0V=0x50A81084;C2M=0x50A11494;C2V=0x40A01084;C4V=0x40000200
DEN=float(1<<37);SG_REF=190464.0
LAM_LCB=0.650000;R44_G_WIN=751535075247388075381266070015836160
EXP_PANEL_SHA="8ca93c9333db761fbe32fc2c5097b213eadf70e93f93338ba069f03c7ffe1be9"
PANEL_B64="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"
FAC=float(R44_G_WIN)*float(1<<52)*(SG_REF*0.125)/(2.0**160)
_P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181,191,193)
K44=tuple(int((p**(1/3)%1)*(1<<32)) for p in _P)
rr=lambda x,n:((x>>n)|(x<<(32-n)))&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
s0=lambda x:(rr(x,7)^rr(x,18)^(x>>3))&M;s1=lambda x:(rr(x,17)^rr(x,19)^(x>>10))&M
ML_REF=(1634229825,1012413955,2815085656,735490749,2563965122,4192954806,2388687441,1981772244,4102718278,2501977266,1459864754,3144871661,1739580083,937465984,3046589579,81697699)
EX_ML=list(ML_REF)
for _t in range(16,44):EX_ML.append((s1(EX_ML[_t-2])+EX_ML[_t-7]+s0(EX_ML[_t-15])+EX_ML[_t-16])&M)
def stp(a,b,c,d,e,f,g,h,w,k):
 t1=(h+S1(e)+((e&f)^((~e&M)&g))+k+w)&M;t2=(S0(a)+((a&b)^(a&c)^(b&c)))&M
 return ((t1+t2)&M,a,b,c,(d+t1)&M,e,f,g)
def r64(st):
 st=(st+0x9E3779B97F4A7C15)&M64
 z=((st^(st>>30))*0xBF58476D1CE4E5B9)&M64
 z=((z^(z>>27))*0x94D049BB133111EB)&M64
 return st,z^(z>>31)
def mk_s20(st):
 u=[]
 for _ in range(6):st,z=r64(st);u.append(z&M)
 A19=(u[0]&(~(CXA|C0M)&M))|(RAPM|C0V);db=u[1]&(~MA19&M);AL18=db|A1_19;AR18=db|A2_19
 gb=u[2]&(~(ME20|C2M)&M);EL19=gb|(E1_20|C2V);ER19=gb|(E2_20|C2V);hb=u[3]&(~ME19&M);EL18=hb|ME19;ER18=hb
 ER17=u[4]|C4V;EL17=(ER17+DE18)&M;AL17=u[5];AR17=AL17^B31
 A20=(RCA+RW20)&M;E20=(RCE+RW20)&M
 return st,(A20,A19,AL18,AL17,E20,EL19,EL18,EL17),(A20,A19,AR18,AR17,E20,ER19,ER18,ER17)
def eval_panel():
 raw=zlib.decompress(base64.b64decode(PANEL_B64))
 prows=[struct.unpack_from("<IHHHH",raw,12*i) for i in range(288)]
 cl=[];g1s=[];cg=[[],[],[]];tr44=tf29=0;rs=[];pn1=1.0-math.exp(-LAM_LCB)
 for ci,(sg64,pr,pf29,fr,ff29) in enumerate(prows):
  coh=ci//96;Rc=sg64/SG_REF;pfl=fr/DEN;pr_=Rc*pfl;gi=pn1*(1.0-math.exp(-FAC*pr_))
  tr44+=fr;tf29+=ff29;rs.append(Rc)
  cl.append('{"core":%d,"cohort":%d,"valid_w19":64,"sum_sg_64":%d,"R_core":%.8f,"pin_r44":%d,"pin_f29":%d,"fl_r44":%d,"fl_f29":%d,"fl_p":%.16e,"prod_i":%.16e}'%(ci,coh,sg64,Rc,pr,pf29,fr,ff29,pfl,pr_))
  g1s.append(gi);cg[coh].append(gi)
 pdok=int(hashlib.sha256(("\n".join(cl)+"\n").encode()).hexdigest()==EXP_PANEL_SHA)
 d99=1.0-0.01**(1.0/288.0);d99c=1.0-0.01**(1.0/96.0);l200=math.log(200.0)
 pos=(1.0-d99)*min(g1s)-8e-5;qcs=[(1.0-d99c)*min(c) for c in cg];pstrat=(sum(qcs)/3.0)-8e-5;cmin=min(qcs)-8e-5
 gm=sum(g1s)/288.0;gv=sum((x-gm)**2 for x in g1s)/287.0
 peb=max(0.0,gm-(math.sqrt(2.0*gv*l200/288.0)+7.0*l200/(3.0*287.0)))-8e-5
 return pdok,round(pos,6),round(pstrat,6),round(peb,6),round(cmin,6),round(tf29/float(tr44),6),round(sum(rs)/288.0,6)
def main():
 req=json.loads(sys.stdin.read());pdok,pos,pstrat,peb,cmin,f29r,rmean=eval_panel();out=[]
 for tr in req.get("trials",[]):
  ti=int(tr.get("trial",tr.get("trial_index",0)));sb=bytes.fromhex(str(tr["seed"]))
  st=int.from_bytes(hashlib.sha256(sb+b"r44v3-h3-live"+struct.pack(">Q",ti)).digest()[:8],"big")
  nd=2048 if ti==0 else 64
  # Live factorized stage-by-stage transition measurement (S21 -> S22 -> S23, S26 -> S29, S29 -> S44) + F_29(k29)!
  s21_ok=s22_ok=s23_ok=s26_to_s29_ok=f29_ok=s44_ok=0
  w29_ref=EX_ML[29];dr0=(s1((w29_ref+B31)&M)-s1(w29_ref))&M
  for _ in range(nd):
   st,L,R=mk_s20(st);ws=[]
   for _k in range(14):st,z=r64(st);ws.append(z&M)
   # S[21] (mk_s20 output): verify exact dA=dE=0 and dH[21] == DE18 (ER17[9]=1 sign verified!)
   if L[0]==R[0] and L[4]==R[4] and ((L[7]-R[7])&M)==DE18:
    s21_ok+=1
    # r=21 (dW21=0) -> S[22] exact dA22=B31, dE22=0
    L=stp(*L,ws[0],K44[21]);R=stp(*R,ws[0],K44[21])
    if ((L[0]-R[0])&M)==B31 and L[4]==R[4]:
     s22_ok+=1
     # r=22 (dW22=0) -> S[23] measure live dA23==0, dE23==0x01f00040
     L23=stp(*L,ws[1],K44[22]);R23=stp(*R,ws[1],K44[22])
     if L23[0]==R23[0] and ((L23[4]-R23[4])&M)==0x01F00040:s23_ok+=1
   # Independent factorized S[26]->S[29] check (dS26=(0,0,0,0,B31,0,0,0x01F00040)):
   R26=(ws[2],ws[3],ws[4],ws[5],ws[6],ws[7],ws[8],ws[9])
   L26=(ws[2],ws[3],ws[4],ws[5],(ws[6]+B31)&M,ws[7],ws[8],(ws[9]+0x01F00040)&M)
   for j in range(3):L26=stp(*L26,ws[10+j],K44[26+j]);R26=stp(*R26,ws[10+j],K44[26+j])
   if tuple((L26[k]-R26[k])&M for k in range(8))==(0,0,0,0,0,0,0,B31):s26_to_s29_ok+=1
   # Independent F_29(k29) live rate check against exact dr0 from ML_REF[29] (expected ~1/8!)
   w29=ws[13]
   if ((s1((w29+B31)&M)-s1(w29))&M)==dr0:f29_ok+=1
   # Verify quiet tail r=29..43 given S[29] diff=(0,..,B31) & dW29=B31 & dW30..43=0:
   Lt=(ws[9],ws[10],ws[11],ws[12],ws[13],ws[0],ws[1],ws[2]);Rt=(ws[9],ws[10],ws[11],ws[12],ws[13],ws[0],ws[1],(ws[2]+B31)&M)
   Lt=stp(*Lt,w29,K44[29]);Rt=stp(*Rt,(w29+B31)&M,K44[29])
   for j in range(14):Lt=stp(*Lt,ws[j],K44[30+j]);Rt=stp(*Rt,ws[j],K44[30+j])
   if Lt==Rt:s44_ok+=1
  # Exact F_29(k29) 8-image algebraic check + DW8/T9 dW23=dW24=0 check
  f29_img={(s1((x+B31)&M)-s1(x))&M for x in (0,1<<6,1<<22,1<<24,1<<31,(1<<6)|(1<<22),(1<<6)|(1<<24),(1<<22)|(1<<24))}
  dw23_ok=int(((DW16+(s0((W8B+DW8)&M)-s0(W8B)))&M)==0)
  obs={"draws":nd,"s21_ok":s21_ok,"s22_ok":s22_ok,"s23_ok":s23_ok,"s26_to_s29_ok":s26_to_s29_ok,"s44_tail_ok":s44_ok,"f29_live_hit":f29_ok,"f29_img_sz":len(f29_img),"dw23_ok":dw23_ok,"complete":1}
  if ti==0:
   obs.update({"panel_digest_ok":pdok,"p_os99_288":pos,"p_os99_strat":pstrat,"p_eb99_bg1":peb,"coh_min_p_os99":cmin,"f29_given_44r":f29r,"R_mean":rmean})
  out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":obs})
 sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
if __name__=="__main__":main()
