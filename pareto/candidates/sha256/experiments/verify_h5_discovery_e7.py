import hashlib,json,struct,sys;M=0xFFFFFFFF;at=0xEBFBC9A8;a3=0x14044AA8;a8,a9,a_,ba=0xFCCCEE0E,0x7CCCEE4E,0x907C348B,0x907C34A3;H,I,aa,J=0x8FEBCBBE,0xAFFFC9FE,0xB079C1A7,0x907DC1A7;K,L,ac,N=0xC647CA46,0xC045CA46,0x542B7058,0x542B5258;af,s,y,C=0xCFA71A15,0xFBCDC570,0xFAC58D71,0x3B283423;ah={0x40017cc1,0x3ffe8341,0x400184c1,0x400284c1,0x40027cc1,0x3ffd8341,0x3ffe7b41,0x3ffd7b41};rr=lambda x,n:((x>>n)|(x<<(32-n)))&M;S1=lambda x:rr(x,6)^rr(x,11)^rr(x,25);s0=lambda x:rr(x,7)^rr(x,18)^(x>>3);s1=lambda x:rr(x,17)^rr(x,19)^(x>>10);ch=lambda e,f,g:((e&f)^((~e&M)&g))&M;mj=lambda a,b,c:(a&b)^(a&c)^(b&c)
def D(d):el,er,al,wl=(s+d)&M,(y+d)&M,(af+d)&M,(C+d)&M;wr=wl^0x80000000;return((el^er)==((s^y)&M)and((al>>31)&1)==1 and((S1(er)-S1(el))&M)==((S1(y)-S1(s))&M)and((ch(er,N,J)-ch(el,ac,aa))&M)==((ch(y,N,J)-ch(s,ac,aa))&M)and((mj(al,L,I)-mj(al,K,H))&M)==((mj(af,L,I)-mj(af,K,H))&M)and((s1(wr)-s1(wl))&M)==((s1(C^0x80000000)-s1(C))&M)and((s0(wr)-s0(wl))&M)==((s0(C^0x80000000)-s0(C))&M))
def j(ag=1<<20):
 o=0;z=(s^y)&M;au=(y-s)&M;av=(af-s)&M;aw=(C-s)&M;az=(ch(y,N,J)-ch(s,ac,aa))&M;a0=(mj(af,L,I)-mj(af,K,H))&M;u,Q=[],0
 for b in range(32):
  tb=(z>>b)&1;d0=((tb&((N>>b)&1))|((1^tb)&((J>>b)&1)))-((aa>>b)&1);d1=(((1^tb)&((N>>b)&1))|(tb&((J>>b)&1)))-((ac>>b)&1);Q+=(d0<<b)
  if d1!=d0:u.append((b,d1-d0))
 ai=(az-Q)&M;p={}
 for m in range(1<<len(u)):
  o+=1
  if(sum((c<<b)for i,(b,c)in enumerate(u)if(m>>i)&1)&M)==ai:
   for i,(b,_)in enumerate(u):p[b]=(m>>i)&1
 v,R=[],0
 for b in range(32):
  d0=mj(0,(L>>b)&1,(I>>b)&1)-mj(0,(K>>b)&1,(H>>b)&1);d1=mj(1,(L>>b)&1,(I>>b)&1)-mj(1,(K>>b)&1,(H>>b)&1);R+=(d0<<b)
  if d1!=d0:v.append((b,d1-d0))
 aj=(a0-R)&M;q={31:1}
 for m in range(1<<len(v)):
  o+=1
  if(sum((c<<b)for i,(b,c)in enumerate(v)if(m>>i)&1)&M)==aj:
   for i,(b,_)in enumerate(v):q[b]=(m>>i)&1
 ap=[{}for _ in range(33)];ap[0][(0,0,0)]=True
 for b in range(32):
  tb,W,X,Y=(z>>b)&1,(au>>b)&1,(av>>b)&1,(aw>>b)&1
  for(ce,ca,cw)in ap[b]:
   for eb in(0,1):
    if b in p and eb!=p[b]:continue
    S=eb+W+ce
    if((S&1)^eb)!=tb:continue
    T=eb+X+ca
    if b in q and(T&1)!=q[b]:continue
    ak=eb+Y+cw;ap[b+1][(S>>1,T>>1,ak>>1)]=True
 am=[]
 def a4(b,ce,ca,cw,ad):
  nonlocal o
  if b==32:
   o+=1
   if o>ag:return True
   d=(ad-s)&M
   if D(d):am.append(d)
   return False
  tb,W,X,Y=(z>>b)&1,(au>>b)&1,(av>>b)&1,(aw>>b)&1
  for eb in(0,1):
   if b in p and eb!=p[b]:continue
   S=eb+W+ce
   if((S&1)^eb)!=tb:continue
   T=eb+X+ca
   if b in q and(T&1)!=q[b]:continue
   ak=eb+Y+cw;ns=(S>>1,T>>1,ak>>1)
   if ns in ap[b+1]:
    if a4(b+1,ns[0],ns[1],ns[2],ad|(eb<<b)):return True
  return False
 U=a4(0,0,0,0,0);return(None if U else sorted(set(am))),o,U
def t(l):
 ds=set(l);an={d for d in ds if((d-0x00200000)&M)in ds and((d+0x00200000)&M)not in ds};A,ae=[],set()
 for b in sorted(an):
  if b in ae:continue
  q4=[(b+(0x80 if k&1 else 0)+(0x08000400 if k&2 else 0))&M for k in range(4)]
  if all(x in an and x not in ae for x in q4):A.append(b);ae.update(q4)
 return A,len(ae)
def V():
 a5=1<<20;l,o,ab=j(a5);assert not ab and len(l)==144,(ab,len(l)if l else None);A,E=t(l);assert len(A)==18 and E==72,(len(A),E);_,a1,aq=j(1000);assert aq and a1==1001;Z=struct.pack("<18I",*A);ao=hashlib.sha256(Z).hexdigest();ax,ay=0,set()
 for hb in(0x15c44080,0x15e44080):
  for m in range(1<<12):
   w=((hb+((m>>9&3)<<22))|(m&7)|((m>>3&1)<<4)|((m>>4&1)<<8)|((m>>5&1)<<15)|((m>>6&1)<<16)|((m>>7&1)<<19)|((m>>8&1)<<21)|((m>>11&1)<<31))&M
   if((w^((w+at)&M))&M)!=a3:continue
   ds=(s0((w+at)&M)-s0(w))&M
   if ds in ah:ax+=1;ay.add(ds)
 a2=bytes.fromhex(ao);r=struct.unpack(">8I",a2);return{"budget_b":a5,"ordinal_n":o,"s17_deltas_found":len(l),"o18_full_octets":len(A),"total_targets":2*E,"w11_valid":ax,"r26_cls_seen":len(ay),"advice_digest_w0":r[0],"advice_digest_w1":r[1],"advice_digest_w2":r[2],"advice_digest_w3":r[3],"advice_digest_w4":r[4],"advice_digest_w5":r[5],"advice_digest_w6":r[6],"advice_digest_w7":r[7],}
def F(tr,sd):
 B=256;G=0;ar=None
 for n in range(B):
  h=hashlib.sha256(f"E7-H5-v1:{tr}:{sd}:{n}".encode()).digest();d=struct.unpack_from("<I",h,0)[0];G+=1
  if D(d):ar=d;break
 return{"budget_b":B,"ordinal_n":G,"found_valid_d":int(ar is not None),"candidate_val":int(ar)if ar is not None else-1,"cap_enforced_ok":int(G<=B),}
a6=json.loads(sys.stdin.read());a7=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":V()if int(it["trial"])==0 else F(int(it["trial"]),it["seed"])}for it in a6["trials"]];sys.stdout.write(json.dumps({"schema_version":1,"trials":a7},separators=(",",":"),sort_keys=True))
