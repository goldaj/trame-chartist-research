from pathlib import Path
from hashlib import sha256
from collections import Counter
import csv,datetime as dt,io,json,sys,zipfile

pin="0a899de2c2adeae414f9420c41ef1e62fbab74f0ff1e516586db4623b2fd451f"
with zipfile.ZipFile(Path(sys.argv[1])) as z:data=z.read("obs.,_initial_release_only.csv")
assert sha256(data).hexdigest()==pin
rows=[]
for r in csv.DictReader(io.StringIO(data.decode("utf-8-sig"))):
    d=r["period_start_date"];v=r["realtime_start_date"]
    assert v>=d
    if not "2017"<=d<"2022" or v>="2022":continue
    try:p=float(r["DCOILBRENTEU"])
    except ValueError:continue
    if p>0:rows.append((d,v,p))
assert len(rows)==len(set(d for d,v,p in rows))==1281
rows=sorted(rows)
def feed(rows):
    live=[];outdated=0;last="";s={}
    for d,v,p in sorted(rows,key=lambda x:(x[1],x[0])):
        s.setdefault(v,[]).append((d,p))
    for v,g in s.items():
        outdated+=sum(d<last for d,p in g)
        newest=max(g)
        if newest[0]>last:
            last=newest[0];live.append((last,v,newest[1]))
    return live,outdated

def glyph(a):
    prev=None;armed=False;born=[];done=[]
    for d,v,x in a:
        if prev is None:prev=x
        dist=10000*abs(x/prev-1)
        if not armed and dist>=100:
            armed=True;born.append((d,v))
        elif armed and dist<=25:
            armed=False;prev=x;done.append((d,v))
    return born,done
fixture=[("2017-01-01","2017-01-02",100),("2017-01-03","2017-01-06",102),("2017-01-04","2017-01-06",100)]
assert len(glyph(fixture)[1])==1 and len(glyph(feed(fixture)[0])[1])==0
live,late=feed(rows);assert live[-1]==rows[-1]
la,lr=glyph(live);ha,hr=glyph(rows)
futures=sorted(set(v for d,v,p in rows))
n=0
for v in futures:
    modified=[(d,e,p if e<=v else 2*p) for d,e,p in rows]
    prev=[x for x in live if x[1]<=v]
    F=[x for x in feed(modified)[0] if x[1]<=v]
    assert prev==F and glyph(prev)==glyph(F)
    n+=1
W=Counter(v for d,v in hr);L=Counter(v for d,v in lr)
out=dict(inner_sha=pin,n_observations=len(rows),n_vintages=len(futures),n_vintage_tokens=len(live),late_older_observations=late,
    observations_vintage_inversions=sum(b[1]<a[1] for a,b in zip(rows,rows[1:])),
    historical_arms=len(ha),information_arms=len(la),historical_returns=len(hr),information_returns=len(lr),
    same_vintage_returns=sum((W&L).values()),different_historical_vintages=len(W),
    historical_returns_multiple_per_vintage=sum(x for x in W.values() if x>1),
    historical_only=sum((W-L).values()),information_only=sum((L-W).values()),prefix_mutations=n)
print(json.dumps(out,indent=2))
