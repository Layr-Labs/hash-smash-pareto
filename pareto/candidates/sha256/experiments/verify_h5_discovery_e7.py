import base64,hashlib,json,struct as st,sys;a6=hashlib.sha256;j=range;h=0xFFFFFFFF;M=st.unpack('<22I',base64.b85decode('sLA{5s7eGBzRT;6{>lHZr@?u!r@?)YM#@LVM#@FNSa2&;SW+ug6&k0{aK+90agD|LBQz*G!F&NgL4*E3!Gr-o!Gr=p!F&QhL4*B2L3{o`L3{l_'));N,P,E,F,H,D,G,C,K,B,w,l,s,y=M[:14];V=set(M[14:]);r=lambda x,n:((x>>n)|(x<<(32-n)))&h;J=lambda x:r(x,6)^r(x,11)^r(x,25);t=lambda x:r(x,7)^r(x,18)^(x>>3);I=lambda x:r(x,17)^r(x,19)^(x>>10);A=lambda e,f,g:((e&f)^((~e&h)&g))&h;k=lambda a,b,c:(a&b)^(a&c)^(b&c)
def O(a):b,c,d,e=(l+a)&h,(s+a)&h,(w+a)&h,(y+a)&h;f=e^0x80000000;return((b^c)==((l^s)&h)and((d>>31)&1)==1 and((J(c)-J(b))&h)==((J(s)-J(l))&h)and((A(c,B,D)-A(b,K,H))&h)==((A(s,B,D)-A(l,K,H))&h)and((k(d,C,F)-k(d,G,E))&h)==((k(w,C,F)-k(w,G,E))&h)and((I(f)-I(e))&h)==((I(y^0x80000000)-I(y))&h)and((t(f)-t(e))&h)==((t(y^0x80000000)-t(y))&h))
def L(ag=1<<20):
 o=0;z=(l^s)&h;au=(s-l)&h;av=(w-l)&h;aw=(y-l)&h;az=(A(s,B,D)-A(l,K,H))&h;a0=(k(w,C,F)-k(w,G,E))&h;u,Q=[],0
 for b in j(32):
  tb=(z>>b)&1;d0=((tb&((B>>b)&1))|((1^tb)&((D>>b)&1)))-((H>>b)&1);d1=(((1^tb)&((B>>b)&1))|(tb&((D>>b)&1)))-((K>>b)&1);Q+=(d0<<b)
  if d1!=d0:u.append((b,d1-d0))
 ai=(az-Q)&h;p={}
 for m in j(1<<len(u)):
  o+=1
  if(sum((c<<b)for i,(b,c)in enumerate(u)if(m>>i)&1)&h)==ai:
   for i,(b,_)in enumerate(u):p[b]=(m>>i)&1
 v,R=[],0
 for b in j(32):
  d0=k(0,(C>>b)&1,(F>>b)&1)-k(0,(G>>b)&1,(E>>b)&1);d1=k(1,(C>>b)&1,(F>>b)&1)-k(1,(G>>b)&1,(E>>b)&1);R+=(d0<<b)
  if d1!=d0:v.append((b,d1-d0))
 aj=(a0-R)&h;q={31:1}
 for m in j(1<<len(v)):
  o+=1
  if(sum((c<<b)for i,(b,c)in enumerate(v)if(m>>i)&1)&h)==aj:
   for i,(b,_)in enumerate(v):q[b]=(m>>i)&1
 ap=[{}for _ in j(33)];ap[0][(0,0,0)]=True
 def _nx(b,ce,ca,cw):
  tb,W,X,Y=(z>>b)&1,(au>>b)&1,(av>>b)&1,(aw>>b)&1
  for eb in(0,1):
   S,T=eb+W+ce,eb+X+ca
   if(b not in p or eb==p[b])and((S&1)^eb)==tb and(b not in q or(T&1)==q[b]):yield eb,(S>>1,T>>1,(eb+Y+cw)>>1)
 for b in j(32):
  for ce,ca,cw in ap[b]:
   for _,ns in _nx(b,ce,ca,cw):ap[b+1][ns]=1
 am=[]
 def a4(b,ce,ca,cw,ad):
  nonlocal o
  if b==32:
   o+=1
   if o>ag:return True
   d=(ad-l)&h
   if O(d):am.append(d)
   return False
  for eb,ns in _nx(b,ce,ca,cw):
   if ns in ap[b+1]:
    if a4(b+1,ns[0],ns[1],ns[2],ad|(eb<<b)):return True
  return False
 U=a4(0,0,0,0,0);return(None if U else sorted(set(am))),o,U
def a2(l):
 c=set(l);f={b for b in c if((b-2097152)&h)in c and((b+2097152)&h)not in c};g,a=[],set()
 for d in sorted(f):
  if d in a:continue
  i=[(d+(128 if k&1 else 0)+(134218752 if k&2 else 0))&h for k in j(4)]
  if all(e in f and e not in a for e in i):g.append(d);a.update(i)
 return g,len(a)
def a3():
 l=1<<20;b,o,g=L(l);assert not g and len(b)==144,(g,len(b)if b else None);c,e=a2(b);assert len(c)==18 and e==72,(len(c),e);_,q,n=L(1000);assert n and q==1001;f,i=0,set()
 for r in(365183104,367280256):
  for a in j(1<<12):
   d=((r+((a>>9&3)<<22))|(a&7)|((a>>3&1)<<4)|((a>>4&1)<<8)|((a>>5&1)<<15)|((a>>6&1)<<16)|((a>>7&1)<<19)|((a>>8&1)<<21)|((a>>11&1)<<31))&h
   if((d^((d+N)&h))&h)!=P:continue
   k=(t((d+N)&h)-t(d))&h
   if k in V:f+=1;i.add(k)
 p=st.unpack('>8I',hashlib.sha256(st.pack('<18I',*c)).digest());return{"budget_b":l,"ordinal_n":o,"s17_deltas_found":len(b),"o18_full_octets":len(c),"total_targets":2*e,"w11_valid":f,"r26_cls_seen":len(i),**{f"advice_digest_w{m}":p[m]for m in j(8)}}
def a5(g,f):
 b=256;c=0;a=None
 for h in j(b):
  e=hashlib.sha256(f"E7-H5-v1:{g}:{f}:{h}".encode()).digest();d=st.unpack_from("<I",e,0)[0];c+=1
  if O(d):a=d;break
 return{"budget_b":b,"ordinal_n":c,"found_valid_d":int(a is not None),"candidate_val":int(a)if a is not None else-1,"cap_enforced_ok":int(c<=b),}
Z=json.loads(sys.stdin.read());a1=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":a3()if int(it["trial"])==0 else a5(int(it["trial"]),it["seed"])}for it in Z["trials"]];sys.stdout.write(json.dumps({"schema_version":1,"trials":a1},separators=(",",":"),sort_keys=True))
