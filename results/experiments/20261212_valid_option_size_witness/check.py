import csv,gzip,math,runpy,sys,json
from datetime import datetime,timezone
from pathlib import Path
_,parser,root=sys.argv
sys.argv=[parser,root]
a=runpy.run_path(parser)
pins,parse,expiry,sig,H=[a[k] for k in ("pins","parse","expiry","sig","H")]
out={}
for d in pins:
    day=datetime.fromisoformat(d).replace(tzinfo=timezone.utc)
    s=int(day.timestamp())*10**6
    hours=[[[0,0] for _ in range(24)] for _ in range(3)]
    obs=[[0,0] for _ in range(24)];seen=set()
    with gzip.open(Path(root)/(d+".csv.gz"),"rt",newline="") as f:
        for r in csv.DictReader(f):
            v=r["symbol"].split("-")
            if len(v)!=4 or v[0]!="BTC" or v[-1] not in ("C","P"):continue
            u=int(r["local_timestamp"])
            if not s<=u<s+24*H or (r["symbol"],r["id"]) in seen:continue
            seen.add((r["symbol"],r["id"]))
            diff=(expiry(v[1])-day.date()).days
            if diff<1:continue
            i,j=(u-s)//H,int(diff>=8)
            val=float(r["amount"])
            assert val>0 and math.isfinite(val) and r["side"] in ("buy","sell")
            sign=1 if (r["side"]=="buy")==(v[-1]=="C") else -1
            for z,k in zip(hours,(1,math.sqrt(val),val)):z[i][j]+=k*sign
            obs[i][j]+=1
    st=[[tuple(sig(v) if abs(v)>1e-10 else 0 for v in x) for x in h] for h in hours]
    assert all(min(x)>0 for x in obs)
    tok=[set(parse(x)) for x in st]
    assert len(tok[0])==a["out"][d]["fresh24"]
    r={}
    for i,k in ((1,"sqrt"),(2,"quantity")):
        pp=st[i]
        m=[sum(x[j]!=y[j] for x,y in zip(st[0],pp)) for j in (0,1)]
        for t in range(len(pp)+1):assert set(parse(pp[:t]))=={z for z in tok[i] if z[0]<t}
        r[k]=dict(changed_sign=m, count=len(tok[i]), same_tokens=len(tok[0]&tok[i]), same_closure=len({x[0] for x in tok[0]}&{x[0] for x in tok[i]}))
    out[d]=r
print(json.dumps(out,sort_keys=True))
