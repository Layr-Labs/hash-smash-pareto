import base64,hashlib,json as y,sys,zlib;o=int;g,f,n,w=y.loads(zlib.decompress(base64.b85decode("c-rk$OOnJO2)z&s<)h>*U48#+%zK)2lD4XAW>&M9iV;Kv#0QVZ!&^x)eag4FT0<w7byIOLT093+o23t~*LH}evgwQFjnql}Tvg3GmFmNksFy)Qr?^k5nsaS!Q2*7Om)Za4KRM?Q=i@9vsxHw!4dU&#u1eAsBjx;907)!zSNTJQ!m2|=_G(ABCMb}$O_NR=Z3Hu{;SfrtNG>0glAxA43<M6FyIAqzoj3aQdlsGqHzQ^Nqh=5j3u~0rLqk%fv2Id-FkzHQUZcTOmt)tAsW-ZWgG6y60BA5<)Ke8TQ4}vO;%}zt#ddnwqdVJZ6t~MsYpe&UR_U{DS10UYK*DGkT`a`-Ftb5jBJVj(c$YAVa%cBFybM=-W=0;jC_+!R?+5UFc<-ES>@J2;i69WL-GGcP9^#t>7$|~)E3`Xy!Dd466mdJ!g18&vHbK+HLoO-3U(^Ue=|y@Sm^SGyJp_R03{=snaR6BbY=G1^k**?JMZSt+6}45=S5dB_ZHnfVTb^ivf$atXd#NpHLGGTYt>+gsWSWx")));p,da,l,ro,nt,rb,i,s=98932,4,913348,0,32,1024,5632,1048576;m={}
def t(u):
 if u not in m:a=n[u];m[u]=f[u]+(max(t(x)for x in a)if a else 0)
 return m[u]
v=sum(c*e for c,e in g);q=l-v;j=t(w);d=p+da+l+ro+nt+i;hd=s-d;r=o(0<=q<=256 and j+rb<=i and d<=1024000 and d<=s);b=[]
for c in y.load(sys.stdin).get("trials",[]):
 tid=o(c["trial"]);h=hashlib.sha256(b"r40-ch35-mem-f2:"+bytes.fromhex(c["seed"])).digest();u=w;ps=f[u];dep=1;k=0
 while n[u]:ch=n[u];u=ch[h[k&31]%len(ch)];ps+=f[u];dep+=1;k+=1
 bi=o.from_bytes(h[:2],"little")%len(g);cnt,esz=g[bi];off=(o.from_bytes(h[2:6],"little")%cnt)*esz;ob={"max_stack_B":j,"peak_ram_B":d,"headroom_B":hd,"fits_mem20":r,"bounds_ok":o(off+esz<=cnt*esz and ps<=j and r==1)};ob.update({"bss_decl_B":v,"bss_pad_B":q,"bss_elf_B":l,"text_B":p,"stk_env_B":i,"n_banks":len(g),"n_funcs":len(f)}if tid==0 else{"path_stack_B":ps,"path_depth":dep,"bank_idx":bi,"bank_off_B":off});b.append({"trial":tid,"message_a_hex":None,"message_b_hex":None,"observations":ob})
y.dump({"schema_version":1,"trials":b},sys.stdout,separators=(",",":"));sys.stdout.write("\n")
