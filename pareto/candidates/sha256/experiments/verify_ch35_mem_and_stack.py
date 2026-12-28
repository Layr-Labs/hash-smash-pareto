import base64,hashlib,json as y,sys,zlib;o=int;g,f,n,w=y.loads(zlib.decompress(base64.b85decode("c-oy(TXMrN2)qy<;%R&qPwsz>E+%&Ds?(+!%L1(c0n4^+79&aJL2ql!F0Cc6LIy>K<*smO+O91e2h_$Yr_7t+7WO)^<XsY*wak_-eOy}FM|)oOcWmC-58rBv7<v4*s=n8OrNkl>IVjJsx}798>Q)jeObTQfKg1L`gN%w%5sMdSQHtZNW~9SNz~*1S<?e|xI)~z)igGVrc1AW_23`s1A^+I0MvGqN6bl_!J!i<4D|!^s6tF-tQFg*4f*g?ziC*LMiYIo&leL2G3@Q58l5KV@vr%tyULUCh(N=zrGg|0qbe)_onR`BqQPP#{EEXmP6Q!`~=9K+CrY>YFImoR!Cs%R|lJERh>f)quKmmvVlD|PRLpnn?Lq0<>L(2^146O}y$(Ao-@XUJawwz{DThO})Va&b&bD0al")));p,da,l,ro,nt,rb,i,s=75380,4,912624,0,32,1024,5632,1048576;m={}
def t(u):
 if u not in m:a=n[u];m[u]=f[u]+(max(t(x)for x in a)if a else 0)
 return m[u]
v=sum(c*e for c,e in g);q=l-v;j=t(w);d=p+da+l+ro+nt+i;hd=s-d;r=o(0<=q<=256 and j+rb<=i and d<=1000000 and d<=s);b=[]
for c in y.load(sys.stdin).get("trials",[]):
 tid=o(c["trial"]);h=hashlib.sha256(b"r40-ch35-mem-f2:"+bytes.fromhex(c["seed"])).digest();u=w;ps=f[u];dep=1;k=0
 while n[u]:ch=n[u];u=ch[h[k&31]%len(ch)];ps+=f[u];dep+=1;k+=1
 bi=o.from_bytes(h[:2],"little")%len(g);cnt,esz=g[bi];off=(o.from_bytes(h[2:6],"little")%cnt)*esz;ob={"max_stack_B":j,"peak_ram_B":d,"headroom_B":hd,"fits_mem20":r,"bounds_ok":o(off+esz<=cnt*esz and ps<=j and r==1)};ob.update({"bss_decl_B":v,"bss_pad_B":q,"bss_elf_B":l,"text_B":p,"stk_env_B":i,"n_banks":len(g),"n_funcs":len(f)}if tid==0 else{"path_stack_B":ps,"path_depth":dep,"bank_idx":bi,"bank_off_B":off});b.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":ob})
y.dump({"schema_version":1,"trials":b},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
