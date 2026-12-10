"""Audit dollar-token growth and composition as distinct blocks."""
from collections import Counter
from datetime import date,timedelta,datetime,timezone
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import math
import json
import sys

FILES={
 "SplyCur":("cm_erc20_supply_2019_2021.json","fea597f98334421d436cef6a5c64b51e46c5f1022dfa532ede2a9d4de2057c86"),
 "AssetEODCompletionTime":("cm_erc20_completion_2019_2021.json","b37de4d6c394ff394221acc0ced60b371f1d5fff8c27cd7a24be3eb279c70c02")}

def read(folder,key):
    path,pin=FILES[key];r=(folder/path).read_bytes();assert sha256(r).hexdigest()==pin
    d={"usdc":{},"usdt_eth":{}}
    for x in json.loads(r)["data"]:
        t=date.fromisoformat(x["time"][:10])
        assert "T00:00:00" in x["time"] and 2019<=t.year<=2021
        a=d[x["asset"]];assert t not in a
        n=Decimal(x[key]);assert n>0
        a[t]=n
    return d

def classify(v):
    x=math.log(v);return int(x>.005)-int(x<-.005)

def branch(a,b,n):
    valid=a.keys()&b.keys();tab=Counter();detail=Counter()
    for d in sorted(valid):
        t=d-timedelta(days=n)
        if not all(t+timedelta(days=k) in valid for k in range(n)):continue
        u,v=a[d],b[d];x,y=a[t],b[t]
        total=(u+v)/(x+y);share=(u/(u+v))/(x/(x+y))
        w=classify(total);s=classify(share)
        tab[f"{w}/{s}"]+=1
        if s>0:
            au,av=classify(u/x),classify(v/y)
            detail[f"{au}/{av}"]+=1
    return dict(pairs=tab.total(),cross=dict(tab),rising_share_breakdown=dict(detail))

def main(p):
    z=read(p,"SplyCur");w=read(p,"AssetEODCompletionTime")
    n=sum(map(len,w.values())); cutoff=int(datetime(2022,1,1,tzinfo=timezone.utc).timestamp())
    print(json.dumps(dict(completion_rows=n,after_cut=sum(v>=cutoff for x in w.values() for v in x.values()),
       audits={n:branch(z["usdc"],z["usdt_eth"],n) for n in (1,7)}),sort_keys=True,indent=2))

if __name__=="__main__":main(Path(sys.argv[1]))
