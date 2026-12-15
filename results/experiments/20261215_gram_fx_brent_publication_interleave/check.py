from pathlib import Path
from hashlib import sha256
from collections import Counter
import csv,datetime as dt,io,json,sys,zipfile

pins=["0a899de2c2adeae414f9420c41ef1e62fbab74f0ff1e516586db4623b2fd451f","0e7bfcc0e5213fb4573f317eeebbfccbc969efe15140c971551b54a4d64cd6db"]
def day(s):return dt.date.fromisoformat(s).toordinal()
start=day("2017-01-01");END=day("2022-01-01")
def parse(path,col,pin):
    with zipfile.ZipFile(Path(path)) as z:data=z.read("obs.,_initial_release_only.csv")
    assert sha256(data).hexdigest()==pin
    d={}
    for x in csv.DictReader(io.StringIO(data.decode("utf-8-sig"))):
        a,b=day(x["period_start_date"]),day(x["realtime_start_date"]);assert b>=a
        if not start<=a<END or b+2>=END:continue
        try:v=float(x[col])
        except ValueError:continue
        if v<=0:continue
        assert a not in d
        d[a]=b+2
    return d
B=parse(sys.argv[1],"DCOILBRENTEU",pins[0]);F=parse(sys.argv[2],"DEXUSEU",pins[1])
def word(B,F):
    x,y=set(B),set(F)
    assert all(start<=d<END for d in x|y)
    return {d:("BF" if d in x and d in y else "B" if d in x else "F") for d in sorted(x|y)}
V=word(B.values(),F.values());obs=word(B,F)
gaps=Counter(b-a for a,b in zip(V,list(V)[1:]))
L=B.keys()&F.keys()
R={}
for label,db,df in [("b_lag1",1,0),("f_lag1",0,1),("both_lag1",1,1)]:
    w=word([d+db for d in B.values() if d+db<END],[d+df for d in F.values() if d+df<END])
    R[label]=dict(counts=Counter(w.values()),changed=sum(w.get(k)!=V.get(k) for k in w.keys()|V.keys()))
assert word([3+start],[3+start])=={3+start:"BF"}
print(json.dumps(dict(pins=pins,brent_numeric=len(B),fx_numeric=len(F),on_observation=Counter(obs.values()),
    on_availability=Counter(V.values()),availability_gaps=gaps,common_observation=len(L),
    lead_counts=Counter("B" if B[d]<F[d] else "F" if F[d]<B[d] else "BF" for d in L),
    changed_word_versus_obs=sum(V.get(k)!=obs.get(k) for k in V.keys()|obs.keys()),delay=R),indent=2))
