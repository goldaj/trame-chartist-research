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
    z.append((int(a[g].compare(a[f])),int(b[g].compare(b[f]))))
def parse(z,duration=False):
    first=None; seen=set(); out={}
    for i,(a,b) in enumerate(z):
        if not a or not b:
            first=None;seen.clear();continue
        if a!=b:
            if first is None:first=i
            seen.add(a);continue
        if first is not None and i-first>=2 and (duration or len(seen)==2):
            out[i]=(a,i-first)
        first=None;seen.clear()
    return out
x=z[1:];late=[(c,z[i][1]) for i,(c,d) in enumerate(x)]
f,d,l=parse(x),parse(x,True),parse(late)
assert f==parse([(b,a) for a,b in x])
for i in range(len(x)+1):
    assert parse(x[:i])=={k:v for k,v in f.items() if k<i}
print(json.dumps(dict(n=len(x),fresh=len(f),duration=len(d),late=len(l),matching_fresh_late=len(set(f)&set(l)),positive=sum(v[0]>0 for v in f.values()))))
