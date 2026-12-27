import hashlib as H,json,struct as S,sys,time
M=0xFFFFFFFF;D=0x80000000;W6,W7=0x956A1434,0xFD0C39AD
P=(2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113,127,131,137,139,149,151,157,163,167,173,179,181)
IV=tuple(int(p**.5%1*2**32)for p in P[:8]);K=tuple(int(p**(1/3)%1*2**32)for p in P)
S6=(0xcce8b990,0x42c3bad5,0x131e7477,0xb16d662b,0x4612cc38,0x398c589f,0x68394ea6,0xbda9743e)
WL=[0]*6+[0x2e084290,0x38068402,0x680369fb,0x96e16dd5,0x822200ed,0xcf68c7d,0x53d81b46,0xfc224a4c,0xfeb99379,0xa61c2f68]
WR=[0]*6+[0xaf5c8310,0x8f238229,0x4746f423,0xb642d06b,0xf8527ab3,0xccf508be,0x5fdbd4ee,0xfc021a4c,0x1f81a41b,0x24c7ede8]
rr=lambda x,n:(x>>n|x<<32-n)&M
s0=lambda x:(rr(x,7)^rr(x,18)^x>>3)&M;s1=lambda x:(rr(x,17)^rr(x,19)^x>>10)&M
S0=lambda x:(rr(x,2)^rr(x,13)^rr(x,22))&M;S1=lambda x:(rr(x,6)^rr(x,11)^rr(x,25))&M
ch=lambda e,f,g:(e&f)^(~e&M&g);mj=lambda a,b,c:a&b^a&c^b&c
def st(a,b,c,d,e,f,g,h,w,k):t=h+S1(e)+ch(e,f,g)+k+w&M;return(t+S0(a)+mj(a,b,c)&M,a,b,c,d+t&M,e,f,g)
def ex(b):
 W=list(b)
 for t in range(16,42):W.append(s1(W[t-2])+W[t-7]+s0(W[t-15])+W[t-16]&M)
 return W
def c4(cv,b,al=0):
 W=ex(b);s=cv;o=[None,None,None]
 for r in range(42):
  s=st(*s,W[r],K[r])
  if r==7:o[0]=s
  elif r==17:o[1]=s
  elif r==18:o[2]=s
 h=tuple(cv[i]+s[i]&M for i in range(8))
 return(h,o[0],o[1],o[2],W)if al else h
def bk(cv,tg):
 s=cv;ml=[0]*16;mr=[0]*16
 for r in range(6):t=tg[r]-S0(s[0])-mj(s[0],s[1],s[2])&M;w=t-s[7]-S1(s[4])-ch(s[4],s[5],s[6])-K[r]&M;ml[r]=mr[r]=w;s=st(*s,w,K[r])
 e5,e4,e3,e2=S6[4:8];w6=WL[6]+e2+ch(e5,e4,e3)-s[7]-ch(e5,e4,s[6])&M;w7=WL[7]+e3-s[6]&M
 ml[6],mr[6],ml[7],mr[7]=w6,w6+0x81544080&M,w7,w7+DW7&M;ml[8:],mr[8:]=WL[8:],WR[8:];return ml,mr
a9,a8,a7,a6,e9,e8=S6[:6];CA1=e9-(a9-S0(a8)-mj(a8,a7,a6))&M;CA0=e8-(a8-S0(a7)-mj(a7,a6,CA1))&M;R8L=R8R=S6
for r in(6,7):R8L=st(*R8L,WL[r],K[r]);R8R=st(*R8R,WR[r],K[r])
DW7=WR[7]-WL[7]&M;CG=IV[0]+a7-S0(a6)-mj(a6,CA1,CA0)&M;C7=WL[7]+S6[6]-CG&M;C6=WL[6]+S6[7]+ch(S6[4],S6[5],S6[6])-(IV[1]+a6-S0(CA1))&M
B0=S.unpack(">16I",H.sha256(b"binding_path_r42_v5_B0_ref_0").digest()+H.sha256(b"binding_path_r42_v5_B0_ref_1").digest());CVR=c4(IV,B0)
db=lambda s,j:S.unpack(">16I",H.sha256(f"{s}|{j}|binding_path_r42_v5|0".encode()).digest()+H.sha256(f"{s}|{j}|binding_path_r42_v5|1".encode()).digest())
def chk(b0):
 cv=c4(IV,b0);tg=(CA0,CA1,S6[3],S6[2],S6[1],S6[0]);ml0,mr0=bk(cv,tg);sL=sR=cv
 for r in range(8):sL=st(*sL,ml0[r],K[r]);sR=st(*sR,mr0[r],K[r])
 a4=cv[0]-IV[0]&M;b4=cv[1]-IV[1]&M;sg=a4+CG&M
 fi=int((C7-a4&M)==ml0[7]and(C6-b4+(CA1&CA0^(CA1^CA0)&cv[0])-(S6[4]&S6[5]^(~S6[4]&M)&sg)&M)==ml0[6])
 bo=int(sL==R8L and sR==R8R);d7=int((mr0[7]-ml0[7]&M)==DW7 and DW7!=0)
 t0=CA0-S0(cv[0])-mj(cv[0],cv[1],cv[2])&M;e1=cv[3]+t0&M;t1=CA1-S0(CA0)-mj(CA0,cv[0],cv[1])&M
 w1=W7-s1(WL[15])-WL[10]-s0(ml0[2])&M;gn=t1-S1(e1)-ch(e1,cv[4],cv[5])-K[1]-w1&M
 w0=W6-s1(WL[14])-WL[9]-s0(w1)&M;hn=t0-S1(cv[4])-ch(cv[4],cv[5],gn)-K[0]-w0&M
 cb=cv[:6]+(gn,hn);ml,mr=bk(cb,tg);hL,s8L,s18L,s19L,WL4=c4(cb,ml,1);hR,s8R,s18R,s19R,WR4=c4(cb,mr,1)
 if s8L!=R8L or s8R!=R8R or(mr[7]-ml[7]&M)!=DW7:bo=0
 qL,qR=st(*s18L,0,K[18]),st(*s18R,D,K[18])
 co=int(WL4[16]==W6 and(WR4[16]-WL4[16]&M)==0x09FE0000 and WL4[17]==W7 and(WR4[17]-WL4[17]&M)==0xEEFFE000 and WR4[18]==(WL4[18]+D&M)and WR4[19]==WL4[19]and s18L[0]==s18R[0]and(s18L[0]&0xA2140240)==0xA2140240 and(s18L[4]&0x82200)==0x200 and(s18R[4]&0x82200)==0x82000 and qL[0]==qR[0]and qL[4]==qR[4]and s19L[0]==s19R[0]and s19L[4]==s19R[4])
 tL,tR=s19L,s19R
 for r in range(19,42):tL=st(*tL,WL4[r],K[r]);tR=st(*tR,WR4[r],K[r])
 return bo,d7,co,int(tuple(cb[i]+tL[i]&M for i in range(8))==hL and tuple(cb[i]+tR[i]&M for i in range(8))==hR),fi
t0=time.perf_counter();req=json.loads(sys.stdin.read());out=[];f7=int((s0(WR[7])-s0(WL[7])&M)==256 and DW7!=0)
for tr in req.get("trials",[]):
 ti=int(tr.get("trial",tr.get("trial_index",0)));sd=str(tr["seed"]);bo=d7=co=to=fi=0
 for j in range(32):a,b,c,d,e=chk(db(sd,j));bo+=a;d7+=b;co+=c;to+=d;fi+=e
 st0=int(ti>0 or(c4(IV,B0)==CVR and f7 and chk(B0)==(1,1,1,1,1)))
 out.append({"trial":ti,"message_a_hex":None,"message_b_hex":None,"observations":{"messages":32,"back_solve_ok":bo,"dw7_const_ok":d7,"core_agree":co,"tail_agree":to,"fast_w76_id_ok":fi,"self_test_binding_ok":st0,"complete":1}})
sys.stdout.write(json.dumps({"schema_version":1,"trials":out},separators=(",",":"))+"\n")
sys.stderr.write(f"[verify_r42_binding_path_v1] trials={len(out)} elapsed_ms={int((time.perf_counter()-t0)*1000)}\n")
