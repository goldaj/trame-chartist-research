from datetime import datetime
import csv,io,zipfile,sys,json
from decimal import Decimal
def read(p):
    with zipfile.ZipFile(p) as z:
        a=list(csv.DictReader(io.StringIO(z.read(z.namelist()[0]).decode())))
    out={}
    for x in a:
        t=datetime.fromisoformat(x["create_time"])
        assert t.date().isoformat()=="2021-11-01"
        q=Decimal(x["sum_open_interest"])
        assert q>0 and (t not in out or out[t]==q)
        out[t]=q
    return out
a,b=map(read,sys.argv[1:])
assert sorted(a)==sorted(b)
t=sorted(a);z=[]
for f,g in zip(t,t[1:]):
    assert (g-f).total_seconds()==300
    z.append((a[g].compare(a[f]),b[g].compare(b[f])))
print(json.dumps(dict(n=len(z),same=sum(x==y for x,y in z),opposite=sum(x*y<0 for x,y in z),one_flat=sum((x==0)!=(y==0) for x,y in z))))
