from decimal import Decimal as D
from datetime import datetime
from pathlib import Path
from statistics import median
import csv,hashlib,io,json,zipfile,sys
def dt(s):return int(datetime.fromisoformat(s+"T00:00:00+00:00").timestamp())*1000
h=86400000
T=list(range(dt("2020-10-01"),dt("2022-01-01"),h))
B={}; hashes={}
expected={"BTCUSDT":"cf97bcbbc1b52099930757de103e2a01cde78a20f0f0495893eda5fce8ebff36","PAXGUSDT":"a72b7e5e931e9ddc6843c809e396035c2b6ebcf63c79179686af7fd6fb5d572b","PAXGBTC":"88ce3bca8cc7a8584f1b4d0441a1e0f5b2d60cfb4af6bf50dd82e4f112d8c256"}
B={}
for p in ("BTCUSDT","PAXGUSDT","PAXGBTC"):
    raw=Path(p+".json").read_bytes()
    assert hashlib.sha256(raw).hexdigest()==expected[p]
    x=json.loads(raw)
    assert [int(r[0]) for r in x]==T and all(int(r[6])-int(r[0])==h-1 for r in x)
    Q=[D(r[4]) for r in x];assert all(k.is_finite() and k>0 for k in Q)
    z=Path(sys.argv[1])/(p+"-1d-2020-10.zip")
    assert hashlib.sha256(z.read_bytes()).hexdigest()==z.with_suffix(".zip.CHECKSUM").read_text().split()[0]
    with zipfile.ZipFile(z) as Z, Z.open(z.with_suffix(".csv").name) as stream:
        y=list(csv.reader(io.TextIOWrapper(stream)))
    assert [int(r[0]) for r in y]==T[:31] and [D(r[4]) for r in y]==Q[:31];B[p]=Q
assert len(T)==457
x,y,z=(B[p] for p in ("BTCUSDT","PAXGUSDT","PAXGBTC"))
s=[a/b for a,b in zip(x,y)]; d=[1/c for c in z]
def sg(a,b):return (a>b)-(a<b)
def stats(I):
    gap=[abs(s[i]/d[i]-1)*10000 for i in I]
    P=[i for i in I if i>0]
    def mismatch(j):return sg(s[j],s[j-1])!=sg(d[j],d[j-1])
    small=[j for j in P if abs(s[j]/s[j-1]-1)*10000<=25]
    large=[j for j in P if j not in set(small)]
    return {"closes":len(gap),"pairs":len(P),"disagreements":sum(map(mismatch,P)),
      "synth_vs_BTCUSDT":sum(sg(s[j],s[j-1])!=sg(x[j],x[j-1]) for j in P),"direct_vs_BTCUSDT":sum(sg(d[j],d[j-1])!=sg(x[j],x[j-1]) for j in P),
      "small":[sum(map(mismatch,small)),len(small)],"large":[sum(map(mismatch,large)),len(large)],
      "median_abs_bp":float(median(gap)),"max_abs_bp":float(max(gap))}
out={"hashes":expected,"2020":stats([i for i,t in enumerate(T) if t<dt("2021-01-01")]),
     "2021":stats([i for i,t in enumerate(T) if t>=dt("2021-01-01")]),"pooled":stats(list(range(len(T))))}
print(json.dumps(out,indent=2))
