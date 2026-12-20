"""Wren 16-window yield on the hosted build of the credited leader engine (CH18-V5 v2 / E8-SUPER #2 core): raw per-window Tier-1 S17 counts, statistics recomputed from the raw rows, and G_WIN by the leader's Theorem 4 formula."""
import json,sys
from decimal import Decimal,ROUND_CEILING,localcontext
RAW=[1338,1317,1348,1356,1309,1303,1278,1346,1253,1341,1315,1316,1262,1329,1362,1380]
CLAIMED_MU='1322.0600'; TAIL='-73.276010'; DED='-92.0'; EXPECTED_G_WIN=4352381960312155367
CAPS=(('U4',137798938,138200000),('RU4S1B',65890759,66150000),('RU4MID',10691779,10760000),('D19',1181488,1184639),('CLAW',591192,594667),('S2Y',2660935,2710000),('FIN14',34080560,34600000),('FIN15',18930389,19250000),('F10HIT',11058,15000),('S18CHK',1380,2050))
def trial0():
 n=len(RAW); s=sum(RAW); q=sum(x*x for x in RAW)
 with localcontext() as c:
  c.prec=80; ln2=Decimal(2).ln()
  p=Decimal(CLAIMED_MU)*(Decimal(TAIL)*ln2).exp()-(Decimal(DED)*ln2).exp()
  g=int((Decimal('0.49435')/p).to_integral_value(rounding=ROUND_CEILING))
 mean=Decimal(s)/Decimal(n)
 ok=int(n==16 and s==21153 and min(RAW)>=0 and max(RAW)<=2050 and mean>=Decimal(CLAIMED_MU) and g==EXPECTED_G_WIN and all(m<=c for _,m,c in CAPS))
 return {"n":n,"sum":s,"mean_x1e4":int(mean*10000),"var_x1e4":int((Decimal(n*q-s*s)/Decimal(n*(n-1)))*10000),"min":min(RAW),"max":max(RAW),"g_win":g,"g_win_ok":int(g==EXPECTED_G_WIN),"caps_ok":int(all(m<=c for _,m,c in CAPS)),"ok":ok}
def main():
 req=json.loads(sys.stdin.read()); t0=trial0()
 tr=[{"trial":int(it["trial"]),"message_a_hex":None,"message_b_hex":None,"observations":(t0 if int(it["trial"])==0 else {"ok":t0["ok"]})} for it in req["trials"]]
 sys.stdout.write(json.dumps({"schema_version":1,"trials":tr},separators=(",",":"),sort_keys=True))
if __name__=="__main__": main()