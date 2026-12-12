import csv,gzip,runpy,sys,json,hashlib,math
from datetime import datetime,timezone
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
_,transfer,grammar,old,root=sys.argv
sys.argv=[transfer,grammar,old,root]
a=runpy.run_path(transfer)
parse,expiry,sig,H,pins=[a[k] for k in ("parse","expiry","sig","H","pins")]
candidate={}
for d,sha in pins.items():
    p=Path(root)/(d+".csv.gz");assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
    day=datetime.fromisoformat(d).replace(tzinfo=timezone.utc)
    s=int(day.timestamp())*10**6
    acc=[[[0,0] for _ in range(24)] for _ in range(2)];obs=[[0,0] for _ in range(24)];seen=set()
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
            amount=float(r["amount"])
            assert r["side"] in ("buy","sell") and amount>0 and math.isfinite(amount)
            pol=1 if (r["side"]=="buy")==(v[-1]=="C") else -1
            acc[0][i][j]+=pol;acc[1][i][j]+=pol*amount;obs[i][j]+=1
    assert all(min(o)>0 for o in obs)
    v0,v1=[[(sig(u) if abs(u)>1e-10 else 0,sig(v) if abs(v)>1e-10 else 0) for u,v in z] for z in acc]
    lag=[(v0[0][0],None)]+[(v0[i][0],v0[i-1][1]) for i in range(1,24)]
    vv=[v0,v1,lag];tags=[dict((i,s) for i,s,k in parse(v)) for v in vv]
    assert len(tags[0])==a["out"][d]["phrases"]
    for v in vv:
        for j in range(len(v)+1):assert parse(v[:j])==[z for z in parse(v) if z[0]<j]
    for i in range(1,24):
        o=(s+(i+1)*H)//10**6
        candidate[o]=(d,*(x.get(i,0) for x in tags))
data,pin=tr.hourly(Path("."),54)
t,y,p,q=[data[k] for k in ("t","y","prior","cut")]
assert pin=="b6de965a7edb789af86ece1e9d705d916e10db1211d8aca05ad1da678d9b1381" and t.max()<1640995200 and len(t)==43800
o=t-3600;y=y.astype(bool);base=q>p
idx=np.array([i for i,v in enumerate(o) if v in candidate]);assert len(idx)==184
days=np.array([candidate[o[i]][0] for i in idx])
blocks=[idx[days==d] for d in sorted(pins)]
rng=np.random.default_rng(20261212)
draw=[np.concatenate([blocks[j] for j in rr]) for rr in rng.integers(len(blocks),size=(2000,len(blocks)))]
def ba(h,l):
    return float((h[l].mean()+(~h[~l]).mean())/2)
def stats(r,c,s):
    h=r>p
    d=[ba(h[z],y[z])-ba(base[z],y[z]) for z in draw]
    return dict(ba=ba(h[idx],y[idx]),brier=float(np.mean((r[idx]-y[idx])**2)),full=ba(h,y),
     emits=int(c.sum()),fixed=int(sum((h==y)&(base!=y))),harmed=int(sum((h!=y)&(base==y))),
     paired95=list(np.quantile(d,[.025,.975])),oracle=ba(np.where(c,y,base),y))
out={"CUT":stats(q,np.zeros_like(base),None)}
for j,k in enumerate(("count","quantity","lag"),1):
    pol=np.array([candidate.get(v,(None,0,0,0))[j] for v in o])
    c=pol!=0;r=np.where(c,np.clip(p+pol*np.maximum(abs(q-p),.01),0,1),q)
    out[k]=stats(r,c,pol)
print(json.dumps(dict(n=len(idx),results=out),sort_keys=True))
