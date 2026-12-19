from decimal import Decimal
from pathlib import Path
from statistics import median
from datetime import datetime
import csv,hashlib,io,json,zipfile
start=int(datetime.fromisoformat("2020-10-01T00:00:00+00:00").timestamp())*1000
D=86400000
out={}; B={}
for pair in ("BTCUSDT","PAXGUSDT","PAXGBTC"):
    p=Path(f"{pair}-1d-2020-10.zip");h=hashlib.sha256(p.read_bytes()).hexdigest();x=p.with_suffix(".zip.CHECKSUM").read_text().split();assert len(x)==2 and x[0]==h and x[1]==p.name
    C={}
    with zipfile.ZipFile(p) as z, z.open(p.with_suffix(".csv").name) as stream:
        for i,r in enumerate(csv.reader(io.TextIOWrapper(stream))):
            t=int(r[0]);assert t==start+i*D and int(r[6])==t+D-1
            q=tuple(Decimal(v) for v in r[1:6]);o,a,b,c,v=q
            assert all(y.is_finite() for y in q) and 0<b<=min(o,c)<=max(o,c)<=a and v>=0
            C[t]=(c,v)
    assert len(C)==31;B[pair]=C;out[pair]={"sha256":h,"rows":len(C),"zero_volume":sum(v==0 for c,v in C.values())}
u=[B["BTCUSDT"][t][0] for t in range(start,start+31*D,D)]
v=[B["PAXGUSDT"][t][0] for t in range(start,start+31*D,D)]
w=[B["PAXGBTC"][t][0] for t in range(start,start+31*D,D)]
S=[a/b for a,b in zip(u,v)];R=[1/c for c in w]
def signs(x):return [int(y>z)-int(y<z) for z,y in zip(x,x[1:])]
a,b,c=map(signs,(S,R,u))
g=[10000*abs(s/r-1) for s,r in zip(S,R)]
print(json.dumps({"archives":out,"common_closes":len(S),"signs_compared":len(a),"direct_vs_ratio_disagree":sum(x!=y for x,y in zip(a,b)),
 "synth_vs_BTCUSDT_disagree":sum(x!=y for x,y in zip(a,c)),"direct_vs_BTCUSDT_disagree":sum(x!=y for x,y in zip(b,c)),
 "ties_synth_direct_usdt":[x.count(0) for x in (a,b,c)],"absolute_diff_bp_median":float(median(g)),"absolute_diff_bp_max":float(max(g))},indent=2))
