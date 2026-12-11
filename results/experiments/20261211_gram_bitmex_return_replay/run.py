from bisect import bisect_left
from collections import Counter
import csv,gzip,sys,json
from decimal import Decimal
M=60000000
def read(p):
    rows=[];due=None; started=0
    with gzip.open(p,"rt") as f:
        for x in csv.DictReader(f):
            t,s=int(x["local_timestamp"]),int(x["funding_timestamp"])
            assert 0<t<s<1640995200*1000000
            if s!=due:due=s;started=t
            gap=Decimal(x["predicted_funding_rate"])-Decimal(x["funding_rate"])
            sign=int(gap>0)-int(gap<0)
            rows.append((t,s,started,sign))
    return rows
def parse(x,h=1):
    out=[];path=[];last=None
    for o,r in x:
        if r is None or r[1]!=last: path=[]
        last=r[1] if r else None
        if not r: continue
        if not path or path[-1]!=r[3]:path.append(r[3])
        if len(path)>=3 and path[-1]==path[-3]:
            out.append((o,last));path=path[-1:]
    return out
def view(rows,delay=0):
    t=[r[0] for r in rows]; n=t[0]//M*M
    assert t==sorted(t)
    out=[]
    for o in range(n+M,t[-1]+1,M):
        j=bisect_left(t,o-delay)-1
        if j<0:
            out.append((o,None));continue
        r=rows[j]
        assert r[0]<o
        if o-r[0]>2*M or r[1]<=o or r[0]-r[2]<M:r=None
        out.append((o,r))
    return out
for p in sys.argv[1:]:
    rows=read(p); a=view(rows); b=view(rows,M)
    av={o:r for o,r in a};bv={o:r for o,r in b}
    for o in sorted(av)[::60]:
        cut=[r for r in rows if r[0]<o]
        prefix=dict(view(cut)); assert all(av[k]==v for k,v in prefix.items())
    shared={o for o in av if av[o] is not None and bv[o] is not None}
    af=[(o,r if o in shared else None) for o,r in a]
    bf=[(o,r if o in shared else None) for o,r in b]
    aa=parse(af);bb=parse(bf)
    for i in range(0,len(a),60):assert parse(af[:i])==[u for u in aa if u[0]<af[i][0]]
    print(json.dumps(dict(minutes=len(a), common=len(shared), tokens=len(aa), late_tokens=len(bb),
      same_cut=len(set(aa)&set(bb)), due_fresh=len({v for _,v in aa}), due_late=len({v for _,v in bb}), sign_changes=sum(av[o][3]!=bv[o][3] for o in shared))))
