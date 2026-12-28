import base64,hashlib,json as y,sys,zlib;o=int;g,f,n,w=y.loads(zlib.decompress(base64.b85decode("c-rk$OOgX22))o-C?CbMq;mgj%tO1AbgY`+Y8F#%3nBvIgWK(9tprr=_%>Io%i^LAfsv77F`3#lY;wJ}Q?!&-9yBhbE@IDBmAFz=o2DRECUsfjzNkp7wYEv^S983~_CNp0Ies{wXA`7i@b=kAyj|8+l62t+Jijb}NG#^A<WH3pR+*w?A4Z};Mgt3^jb+l(Mw`J*YdpkKDTwW(QY5HRrvc|-HG>v|upGbojlOx3_g)ca0kdWpRu<MQshc=L(6VkqelT&AMINKkRL8linyJ@xNe98=WB}C2Y^9zEL?J9*Cdl4Qr58QuX)oRBNTa-cELwd(m})hB*752jdl->08%BpZm{u99LA^xYW0|lHS9rOy#~xoMSNY5txnH7id9wXDz~|$8$720(F^$4KfxzuXWOSIr2Am8P$<P(sU3S5yNbnSxo@rs+jd3g3bor25O0O5ygdloBuM^XXZs-mIqGzDOPR#?%Dq%yUzKLWP=`ONe<h!WtqP~k_7mX!aS8nk{3k{451oWY{rG>e>v$pOZX^ons")));p,da,l,ro,nt,rb,i,s=102378,4,913348,0,32,1024,5632,1048576;m={}
def t(u):
 if u not in m:a=n[u];m[u]=f[u]+(max(t(x)for x in a)if a else 0)
 return m[u]
v=sum(c*e for c,e in g);q=l-v;j=t(w);d=p+da+l+ro+nt+i;hd=s-d;r=o(0<=q<=256 and j+rb<=i and d<=1024000 and d<=s);b=[]
for c in y.load(sys.stdin).get("trials",[]):
 tid=o(c["trial"]);h=hashlib.sha256(b"r40-ch35-mem-f2:"+bytes.fromhex(c["seed"])).digest();u=w;ps=f[u];dep=1;k=0
 while n[u]:ch=n[u];u=ch[h[k&31]%len(ch)];ps+=f[u];dep+=1;k+=1
 bi=o.from_bytes(h[:2],"little")%len(g);cnt,esz=g[bi];off=(o.from_bytes(h[2:6],"little")%cnt)*esz;ob={"max_stack_B":j,"peak_ram_B":d,"headroom_B":hd,"fits_mem20":r,"bounds_ok":o(off+esz<=cnt*esz and ps<=j and r==1)};ob.update({"bss_decl_B":v,"bss_pad_B":q,"bss_elf_B":l,"text_B":p,"stk_env_B":i,"n_banks":len(g),"n_funcs":len(f)}if tid==0 else{"path_stack_B":ps,"path_depth":dep,"bank_idx":bi,"bank_off_B":off});b.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":ob})
y.dump({"schema_version":1,"trials":b},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
