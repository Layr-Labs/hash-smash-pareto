"""R42 f9fe_9344_k26 H6 fresh panel: 32768 cores from the organizer seed give F_27|42R LCB99; claim p_os99 re-evaluated with min(.125,LCB) (stdlib, 0 file reads)."""
import base64,hashlib,json,math,struct,sys,zlib
M=0xFFFFFFFF;B=0x80000000;R64=(1<<64)-1
PB="eNodVX1s01UUve8yEHAykTHK2KTvPj6GzGWTOiYqNmHEoTPwRw0fTugGIVUBJ4JOWLQgMQ0upn+gLAG0CglTSRxhMWPB0CDRhkyzRCBEEDoBmXPiGMV17gPv4Z9leb/7zjv3nHNvd31saTLXnBWaxacfF+oyHQeFeo231NKgCU93NGQKZwnlcIdf6D/TtVrIy/E1QimT+MHSLXPoqlAJ184X6jNDd4SKuKpbaBwHyVEWB+c7+stc2y8k3PWK0J9m3VqhbI5vs/Svqb8InIJeoRumb4wjywvqreL8GBSaws23gNmcFrqPNyvmoAnNFa1ZmhJ9N7nG6d3oFqfcwhFRNO9yoX/M/kGh+7nhBUcjpjUXONcW48WMi+Dv1V7+MF3VjojDly1dNEdWCd01E9LoeugLq8w75oF/3SGhpBnKd5Q2ZW86umOWvepoDsdXOxow3hLR88c+EDLszYRuptQpq8gpq2ixz3B+IdPRdRN6BJzj71jycOoGzhcqZp+JNaKLFTPRu2ebqM6ZFUKTOPWGUD7nFYI5tVr62fgUYQKXe4W6TVuV0ChuzEN9oaoxYOor8TdZbrUmNgmsAo342nJUaCzXL0RfsfedqtcQvdeFFXqUG27i3XSWEHN6WCiXWyzUSwas1qQ3weWyIqHp7OsTGs+eHKExvEBr7hia7CiDkxHwv/S5qL/ty6FJb69VhLadQv1mw3xwnrjI0VWz5SiUj++zikNToLZ/iWhfwVlwrSAhdM7sacKtHo+l28bbZumCqXOiiiW+FPrVdH3k6G8T2iOqZ9PbSFG0BlqVTRO6bLwDVh2vDTrNCambI2bmdqFMrjhr6SEOjoaP3n2opCfBqkr7fZrDT0DJ5E50lMpw1GlCL+FrnrLqMZFn7nU6aFXPrpNCpdz6ulX3/VPRi68VmMsq4ObqtU6Rm85bGs3+41DeNx7IVCA6Wb5SuFastyby5uvIYTjH6f+pc0I3TfteS3nc0IhMrpgtqmrdh3CteTeYh58VVaM4B3M0YZ1Tpyq241bbSihfeAYMJY278Q7gJ3yiKoXDlgr4RBo6ZM/GLKQ1Sw9wugRq04uiyFHVtt3synbKObESE5p5W1TzWB3qa/oxa7n33PHHcbfqAPqKDCBpPceBsHEruti9BF4EF+NWy1arJ5G3rHJoLIICHYJsxNaLvtKj7neaFTvAsH2cU/UapgE/9rXQXJ6j+mcyHYXvJ5Vbp6mrgXrpYas44fdEU+TXSbli/EuRyVPz8OKxvchk3RC4tR9w2lH4LqYmuREaVhahi27dEtO4Uacym0P6imJWI2ObduBWximhX0y0GunarMoTP5cPzTeswv9dU+Fv4GXwCWXjPNIPVSuPIZnhDXi9ejnUWNZkdQv1vIsJCqx35Jja4Eh5PlKdGIXNcDiAShrrqIwvFIBnLTvN281aKBDVuc7ivCzMafO3cLBmEXQb6QPC2U+t7s9PXsPseBhapXq8ulUK45auGWqBtjM8TmsClyw9zJTr9NYZH7Z6Rz+66PAge/Wq9gyOrkdyntKt+5uhEuS5zMGL0Fb4S99YnaziBUJTORXDSeInMP+qxKnmRX6nX2NVTnfU4RFw7suDMr/PheP1z8OX8mqhMybeiV+HUDdmyn/F0rAp/s7qhD54Gb8slI9sRA9CpYYAEt40CnqSdsp8eiOQg8P42nQMO+3IELq49D22GZ2wWhka8dJ58z/aL8ti"
G=55153660890588066711863296.;SG=190464.;DEN=float(1<<37)
BR=((18112.,286343168.),(16960.,286392320.),(16960.,286343168.),(18112.,286392320.))
K19=int(71**(1/3)%1*(1<<32))
S0=lambda x:(((x>>2)|(x<<30))^((x>>13)|(x<<19))^((x>>22)|(x<<10)))&M
S1=lambda x:(((x>>6)|(x<<26))^((x>>11)|(x<<21))^((x>>25)|(x<<7)))&M
s1=lambda x:(((x>>17)|(x<<15))^((x>>19)|(x<<13))^(x>>10))&M
def stp(a,b,c,d,e,f,g,h,w,k):
    t=(h+S1(e)+((e&f)^((~e&M)&g))+k+w)&M;u=(S0(a)+((a&b)^(a&c)^(b&c)))&M
    return((t+u)&M,a,b,c,(d+t)&M,e,f,g)
def r64(s):
    s=(s+0x9E3779B97F4A7C15)&R64;z=((s^(s>>30))*0xBF58476D1CE4E5B9)&R64;z=((z^(z>>27))*0x94D049BB133111EB)&R64
    return s,z^(z>>31)
def core(u):
    A=(u[0]&(~(0xA2140240|0x58A91495)&M))|(0xA2140240|0x50A81084);d=u[1]&(~0x22140240&M)
    g=u[2]&(~(0x00082200|0x50A11494)&M);h=u[3]&(~0x20040200&M);r=u[4]|0x40000200;a=u[5];a8=(0xEC5CD88C+0xD2221AE6)&M;e8=(0xD335BA54+0xD2221AE6)&M
    return(a8,A,d|0x02000040,a,e8,g|(0x200|0x40A01084),h|0x20040200,(r+0x7FFFFE00)&M),(a8,A,d|0x20140200,a^B,e8,g|(0x82000|0x40A01084),h,r)
def bounds(f):
    F=[G*262144.*65536.*(x*y*SG*f)/2.**160 for x,y in BR];raw=zlib.decompress(base64.b64decode(PB));g1=[];cg=[[],[],[]]
    for i in range(288):
        sg,fr=struct.unpack_from("<IH",raw,6*i);p=sg/SG*(fr/DEN);t=math.exp(-186.);rem=1.-t;gi=0.
        for k in range(1,192):
            t*=186./k
            if t>1e-15:gi+=t*.25*sum(1.-math.exp(-k*c*p)for c in F)
            rem-=t
        gi+=max(0.,rem)*.25*sum(1.-math.exp(-192.*c*p)for c in F);g1.append(gi);cg[i//96].append(gi)
    d1=1.-.01**(1./288);d2=1.-(.01/3)**(1./96);d3=1.-.01**(1./96);L=math.log(200.);cm=[min(c)for c in cg]
    gm=sum(g1)/288.;gv=sum((x-gm)**2 for x in g1)/287.
    return(1-d1)*min(g1)-8e-5,(1-d2)*sum(cm)/3.-8e-5,max(0.,gm-math.sqrt(2.*gv*L/288)-7.*L/(3.*287))-8e-5,min((1-d3)*c-8e-5 for c in cm)
def run(sb,n=32768,nd=128):
    co=[[],[],[]];th=tf=0
    for ci in range(n):
        st=int.from_bytes(hashlib.sha256(sb+b"H6-f9fe-fresh"+struct.pack(">Q",ci)).digest()[:8],"big");u=[]
        for _ in range(6):st,z=r64(st);u.append(z&M)
        l,r=core(u);st,z=r64(st);l=stp(*l,z&M,K19);r=stp(*r,z&M,K19);tf+=int(((l[0]-r[0])&M)!=B or l[4]!=r[4]);h=0
        for _ in range(nd):
            st,z=r64(st);w=(z>>32)&M;h+=((s1((w+B)&M)-s1(w))&M)==0xFFE05000
        co[ci%3].append(h/nd);th+=h
    N=n*nd;q=th/N;lcb=max(0.,q-2.326348*math.sqrt(q*(1-q)/N))
    m=[sum(c)/len(c)for c in co];v=[sum((x-m[i])**2 for x in co[i])/(len(co[i])-1)for i in range(3)];mg=sum(m)/3
    af=(sum(len(co[i])*(m[i]-mg)**2 for i in range(3))/2)/max(sum((len(co[i])-1)*v[i]for i in range(3))/(n-3),1e-12)
    a=bounds(min(.125,lcb));c=bounds(.125)
    return{"regen_cores":n,"live_f27_draws":N,"live_f27_rate":round(q,6),"live_f27_lcb99":round(lcb,6),"total_r19_fails":tf,"live_anova_F":round(af,6),"fresh_p_os99_288":round(a[0],6),"fresh_p_os99_strat":round(a[1],6),"fresh_p_eb99_bg1":round(a[2],6),"fresh_coh_min_p_os99":round(a[3],6),"ctrl_p_os99_288_at_0p125":round(c[0],6),"ctrl_p_os99_strat_at_0p125":round(c[1],6),"fresh_ge_039":int(min(a[0],a[1],a[3])>=.39 and tf==0 and af<6.),"complete":1}
def main():
    t=json.loads(sys.stdin.read()).get("trials",[]);o=run(bytes.fromhex(str(t[0]["seed"])))if t else{}
    sys.stdout.write(json.dumps({"schema_version":1,"trials":[{"trial":int(x.get("trial",0)),"message_a_hex":None,"message_b_hex":None,"observations":o if int(x.get("trial",0))==0 else{"complete":1}}for x in t]},separators=(",",":"))+"\n")
if __name__=="__main__":main()
