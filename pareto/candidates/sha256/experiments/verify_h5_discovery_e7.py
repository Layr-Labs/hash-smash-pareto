import base64,hashlib,json,struct as st,sys;j=range;h=0xFFFFFFFF;O=st.unpack('<22I',base64.b85decode('sLA{5s7eGBzRT;6{>lHZr@?u!r@?)YM#@LVM#@FNSa2&;SW+ug6&k0{aK+90agD|LBQz*G!F&NgL4*E3!Gr-o!Gr=p!F&QhL4*B2L3{o`L3{l_'));M,a1,E,D,J,F,C,B,K,G,y,k,s,t=O[:14];V=set(O[14:]);r=lambda x,n:((x>>n)|(x<<(32-n)))&h;I=lambda x:r(x,6)^r(x,11)^r(x,25);w=lambda x:r(x,7)^r(x,18)^(x>>3);H=lambda x:r(x,17)^r(x,19)^(x>>10);A=lambda e,f,g:((e&f)^((~e&h)&g))&h;l=lambda a,b,c:(a&b)^(a&c)^(b&c)
def N(a):e,c,b,d=(k+a)&h,(s+a)&h,(y+a)&h,(t+a)&h;f=d^0x80000000;return((e^c)==((k^s)&h)and((b>>31)&1)==1 and((I(c)-I(e))&h)==((I(s)-I(k))&h)and((A(c,G,F)-A(e,K,J))&h)==((A(s,G,F)-A(k,K,J))&h)and((l(b,B,D)-l(b,C,E))&h)==((l(y,B,D)-l(y,C,E))&h)and((H(f)-H(d))&h)==((H(t^0x80000000)-H(t))&h)and((w(f)-w(d))&h)==((w(t^0x80000000)-w(t))&h))
def L(ag=1<<20):
 o=0;z=(k^s)&h;au=(s-k)&h;av=(y-k)&h;aw=(t-k)&h;az=(A(s,G,F)-A(k,K,J))&h;a0=(l(y,B,D)-l(y,C,E))&h;u,Q=[],0
 for b in j(32):
  tb=(z>>b)&1;d0=((tb&((G>>b)&1))|((1^tb)&((F>>b)&1)))-((J>>b)&1);d1=(((1^tb)&((G>>b)&1))|(tb&((F>>b)&1)))-((K>>b)&1);Q+=(d0<<b)
  if d1!=d0:u.append((b,d1-d0))
 ai=(az-Q)&h;p={}
 for m in j(1<<len(u)):
  o+=1
  if(sum((c<<b)for i,(b,c)in enumerate(u)if(m>>i)&1)&h)==ai:
   for i,(b,_)in enumerate(u):p[b]=(m>>i)&1
 v,R=[],0
 for b in j(32):
  d0=l(0,(B>>b)&1,(D>>b)&1)-l(0,(C>>b)&1,(E>>b)&1);d1=l(1,(B>>b)&1,(D>>b)&1)-l(1,(C>>b)&1,(E>>b)&1);R+=(d0<<b)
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
   d=(ad-k)&h
   if N(d):am.append(d)
   return False
  for eb,ns in _nx(b,ce,ca,cw):
   if ns in ap[b+1]:
    if a4(b+1,ns[0],ns[1],ns[2],ad|(eb<<b)):return True
  return False
 U=a4(0,0,0,0,0);return(None if U else sorted(set(am))),o,U
def a5(l):
 b=set(l);i={c for c in b if((c-2097152)&h)in b and((c+2097152)&h)not in b};k,a=[],set()
 for d in sorted(i):
  if d in a:continue
  g=[(d+(128 if f&1 else 0)+(134218752 if f&2 else 0))&h for f in j(4)]
  if all(e in i and e not in a for e in g):k.append(d);a.update(g)
 return k,len(a)
def a3():
 l=1<<20;b,q,g=L(l);assert not g and len(b)==144,(g,len(b)if b else None);d,e=a5(b);assert len(d)==18 and e==72,(len(d),e);_,p,o=L(1000);assert o and p==1001;k,i=0,set()
 for r in(365183104,367280256):
  for a in j(1<<12):
   c=((r+((a>>9&3)<<22))|(a&7)|((a>>3&1)<<4)|((a>>4&1)<<8)|((a>>5&1)<<15)|((a>>6&1)<<16)|((a>>7&1)<<19)|((a>>8&1)<<21)|((a>>11&1)<<31))&h
   if((c^((c+M)&h))&h)!=a1:continue
   f=(w((c+M)&h)-w(c))&h
   if f in V:k+=1;i.add(f)
 n=st.unpack('>8I',hashlib.sha256(st.pack('<18I',*d)).digest());return{"budget_b":l,"ordinal_n":q,"s17_deltas_found":len(b),"o18_full_octets":len(d),"total_targets":2*e,"w11_valid":k,"r26_cls_seen":len(i),**{f"advice_digest_w{m}":n[m]for m in j(8)}}
def a2(h,f):
 b=256;c=0;a=None
 for e in j(b):
  g=hashlib.sha256(f"E7-H5-v1:{h}:{f}:{e}".encode()).digest();d=st.unpack_from("<I",g,0)[0];c+=1
  if N(d):a=d;break
 return{"budget_b":b,"ordinal_n":c,"found_valid_d":int(a is not None),"candidate_val":int(a)if a is not None else-1,"cap_enforced_ok":int(c<=b),}
P=json.loads(sys.stdin.read());Z=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":a3()if int(it["trial"])==0 else a2(int(it["trial"]),it["seed"])}for it in P["trials"]];sys.stdout.write(json.dumps({"schema_version":1,"trials":Z},separators=(",",":"),sort_keys=True))
