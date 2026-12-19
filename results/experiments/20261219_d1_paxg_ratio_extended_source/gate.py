from decimal import Decimal as D
from datetime import datetime
from pathlib import Path
from statistics import median
import csv,hashlib,io,json,zipfile,sys
def dt(s):return int(datetime.fromisoformat(s+"T00:00:00+00:00").timestamp())*1000
h=86400000
T=list(range(dt("2020-10-01"),dt("2022-01-01"),h))
B={}; hashes={}
def fields(r):
    q=tuple(map(D,r[1:6]));o,H,L,c,v=q
    assert all(x.is_finite() for x in q) and 0<L<=min(o,c)<=max(o,c)<=H and v>=0
    return q
for p in ("BTCUSDT","PAXGUSDT","PAXGBTC"):
    raw=Path(p+".json").read_bytes();x=json.loads(raw)
    assert [int(r[0]) for r in x]==T and all(int(r[6])-int(r[0])==h-1 for r in x)
    Q=[fields(r) for r in x];B[p]=[q[3] for q in Q]
    z=Path(sys.argv[1])/(p+"-1d-2020-10.zip"); zs=hashlib.sha256(z.read_bytes()).hexdigest()
    assert z.with_suffix(".zip.CHECKSUM").read_text().split()[0]==zs
    with zipfile.ZipFile(z) as Z, Z.open(z.with_suffix(".csv").name) as stream:
        y=list(csv.reader(io.TextIOWrapper(stream)))
    assert len(y)==31 and [int(r[0]) for r in y]==T[:31]
    Y=[fields(r) for r in y]
    diff={k:sum(a[i]!=b[i] for a,b in zip(Y,Q[:31])) for i,k in enumerate(("open","high","low","close","volume"))}
    hashes[p]={"api":hashlib.sha256(raw).hexdigest(),"oct2020_checksum":zs,"october_field_mismatch":diff,"rows":len(Q),"zero_volume_days":sum(q[4]==0 for q in Q)}
assert len(T)==457
print(json.dumps({"hashes":hashes,"qualified_all_fields":all(sum(r["october_field_mismatch"].values())==0 for r in hashes.values())},indent=2))
