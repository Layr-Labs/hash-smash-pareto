import hashlib,json,sys
M=0xFFFFFFFF;R=lambda x,n:((x>>n)|((x<<(32-n))&M))&M
s0=lambda x:(R(x,7)^R(x,18)^(x>>3))&M;s1=lambda x:(R(x,17)^R(x,19)^(x>>10))&M
S0=lambda x:(R(x,2)^R(x,13)^R(x,22))&M;S1=lambda x:(R(x,6)^R(x,11)^R(x,25))&M
ch=lambda e,f,g:(g^(e&(f^g)))&M;mj=lambda a,b,c:(b^((a^b)&(c^b)))&M
B7,DW16,DW15,DW11,DW13,K16,K15,K13=0xFD0C39AD,0xEEFFE000,0x09FE0000,0x0C03B9A8,0x20C810A2,0xE49B69C1,0xC19BF174,0x80DEB1FE
KS=(16,64,128,256,512,1024);C=[]
for i in range(64):
 w=B7
 for b,m in enumerate(KS):
  if((i^(i>>1))>>b)&1:w^=m
 C.append(w)
def sb(a1,a0,b0,c0,e1,e0,f0,g0,kw):
 t=(a1-(S0(a0)+mj(a0,b0,c0)))&M;return(e1-t)&M,(t-S1(e0)-ch(e0,f0,g0)-kw)&M
def rt(sd):
 st=[int.from_bytes(hashlib.sha256(sd.encode()).digest()[:8],"big")]
 def rn():
  st[0]=(st[0]+0x9E3779B97F4A7C15)&0xFFFFFFFFFFFFFFFF;z=st[0]
  z=((z^(z>>30))*0xBF58476D1CE4E5B9)&0xFFFFFFFFFFFFFFFF
  return(((z^(z>>27))*0x94D049BB133111EB)&0xFFFFFFFFFFFFFFFF)>>31&M
 t0,t1=(-DW15)&M,(-DW11)&M
 co=int(len(set(C))==64 and all(((s0((w+DW16)&M)-s0(w))&M)==t0 and((s1((w+DW16)&M)-s1(w))&M)==t1 for w in C)and all(bin(C[i]^C[i-1]).count("1")==1 for i in range(1,64)))
 a16,al15,ar15,al14,ar14,d17,d17p,el16,er16,el15,er15,el14,er14,h17,h17p=[rn()for _ in range(15)]
 hd,hb=sb(a16,al15,al14,d17,el16,el15,el14,h17,K16);hdp,hbp=sb(a16,ar15,ar14,d17p,er16,er15,er14,h17p,K16)
 T5=(al15-(S0(al14)+mj(al14,d17,hd)))&M;T5p=(ar15-(S0(ar14)+mj(ar14,d17p,hdp)))&M
 A2,A2p=(el15-T5)&M,(er15-T5p)&M
 A1,A1p=(el14-(al14-(S0(d17)+mj(d17,hd,A2))))&M,(er14-(ar14-(S0(d17p)+mj(d17p,hdp,A2p))))&M
 T3=(d17-(S0(hd)+mj(hd,A2,A1)))&M;T3p=(d17p-(S0(hdp)+mj(hdp,A2p,A1p)))&M
 A0,A0p=(h17-T3)&M,(h17p-T3p)&M
 T2=(hd-(S0(A2)+mj(A2,A1,A0)))&M;T2p=(hdp-(S0(A2p)+mj(A2p,A1p,A0p)))&M
 C5b,C3T,dT=(T5-S1(el14)-K15)&M,(T3-K13)&M,(T3p-T3-DW13)&M;bad=0
 for w in C:
  d,h=sb(a16,al15,al14,d17,el16,el15,el14,h17,(K16+w)&M);dp,hp=sb(a16,ar15,ar14,d17p,er16,er15,er14,h17p,(K16+((w+DW16)&M))&M)
  a9,a9p=(h-T2)&M,(hp-T2p)&M;e,ep=(hb-w)&M,(hbp-((w+DW16)&M))&M;s,sp=S1(e),S1(ep)
  rd=((T3p-S1(hp))-(T3-S1(h))-DW13+(S0(a9p)-A0p)-(S0(a9)-A0))&M
  gd=((dT-(sp-s))+(S0(a9p)-A0p)-(S0(a9)-A0))&M
  if d!=hd or dp!=hdp or h!=e or hp!=ep or((T5-S1(el14)-ch(el14,h17,h)-K15)&M)!=((C5b-ch(el14,h17,e))&M)or((T3-S1(h)-K13)&M)!=((C3T-s)&M)or rd!=gd:bad+=1
 return{"cube_64_ok":co,"hoist_bad":bad,"hoist_ok":int(bad==0)}
trs=json.loads(sys.stdin.read()).get("trials",[])
sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(t.get("trial",t.get("trial_index",0))),"message_a_hex":None,"message_b_hex":None,"observations":rt(str(t["seed"]))}for t in trs]},separators=(",",":"))+"\n")
