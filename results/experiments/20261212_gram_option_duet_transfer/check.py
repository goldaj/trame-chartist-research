import csv,gzip,hashlib,runpy,sys,json
from datetime import datetime,timezone
from pathlib import Path
from statistics import median
_,parser,old,root=sys.argv
sys.argv=[parser,old]
a=runpy.run_path(parser)
parse,expiry,sig,H=[a[k] for k in ("parse","expiry","sig","H")]
pins={
"2019-10-01":"4361a3d735644b30df50ac7e9b9b55d7d3997032c1d9a23663527518388c4105",
"2019-12-01":"180cc642dab5859e96add84186cc3abd21df8a07345a28f508809da285b12657",
"2020-04-01":"6c69b2a33933a94157671874d44720692ab5ee32a09aff447eae726b22cf7fb7",
"2020-07-01":"83f3af2733e513b4b775c0c52ae886d8408128bef3785fe731cc5ca1e2ee6f58",
"2020-10-01":"81133d559aeb62015e19ddae6728d8b6948a86aafcb9e13f241c61334ddc2ed3",
"2021-02-01":"353f9417c7a43e1a15309f760232d5f9b5f5a2a1e5de188008b23d83d5d6b29c",
"2021-04-01":"6bf25d1f7f57b481dcbf74cccc0f112c92c9f16b9cea04bb894aea1f6bcd63c0",
"2021-10-01":"e36dc0b88444c8d2125cb8af8325a013049b1add10d7603e612783cd77896fae"}
def rotations(x):
    at=[i for i,(_,b) in enumerate(x) if b not in (0,None)]
    v=[x[i][1] for i in at]
    for j in range(1,len(v)):
        w=v[j:]+v[:j]
        if w==v:continue
        z=x.copy()
        for i,k in zip(at,w):z[i]=(z[i][0],k)
        assert sorted(b[1] for b in z if b[1] is not None)==sorted(b[1] for b in x if b[1] is not None)
        assert [i for i,(_,b) in enumerate(z) if b not in (0,None)]==at
        yield z
out={}
for d,sha in pins.items():
    p=Path(root)/(d+".csv.gz");assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
    day=datetime.fromisoformat(d).replace(tzinfo=timezone.utc);s=int(day.timestamp())*10**6
    acc=[[0,0] for _ in range(24)];obs=[[0,0] for _ in range(24)];seen=set()
    with gzip.open(p,"rt",newline="") as f:
        for r in csv.DictReader(f):
            v=r["symbol"].split("-")
            if len(v)!=4 or v[0]!="BTC" or v[-1] not in ("C","P"): continue
            u=int(r["local_timestamp"])
            if not s<=u<s+24*H or (r["symbol"],r["id"]) in seen:continue
            seen.add((r["symbol"],r["id"]))
            dt=(expiry(v[1])-day.date()).days
            if dt<1:continue
            i,j=(u-s)//H,int(dt>=8)
            acc[i][j]+=1 if (r["side"]=="buy")==(v[-1]=="C") else -1
            obs[i][j]+=1
    x=[tuple(sig(k) if n else None for k,n in zip(c,o)) for c,o in zip(acc,obs)]
    assert all(min(o)>0 for o in obs)
    real=set(parse(x)); rot=[set(parse(z)) for z in rotations(x)]
    assert rot
    k=sorted(map(len,rot))
    band=[k[int((len(k)-1)*.05)],k[mathceil] if (mathceil:=int((len(k)-1)*.95+.999999))<len(k) else k[-1]]
    out[d]=dict(phrases=len(real),null_range=band,null_median=median(k),rotations=len(k),
                 same_mean=sum(len(real&a) for a in rot)/len(rot))
print(json.dumps(out,sort_keys=True))
