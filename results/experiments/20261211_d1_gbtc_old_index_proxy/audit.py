from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path
import numpy as np,csv,hashlib,sys,json
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
p=Path("input");assert hashlib.sha256(tr.files(p,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
ht,hx=read("H1",p,3600);x={int(t):v for t,v in zip(ht,hx)}
a={}
for r in csv.DictReader(open(sys.argv[1])):
    d=r["date"];assert d<"2022-01-01"
    t=int(datetime.fromisoformat(d).replace(hour=16,tzinfo=ZoneInfo("America/New_York")).timestamp())
    idx=[t-i*3600 for i in range(24)]
    assert max(idx)==t and all(u in x for u in idx)
    k=np.stack([x[u] for u in idx]); y=float(r["old_index"])
    arms=dict(spot=k[0,3],time_mean=k[:,3].mean(),volume_weighted_approx=np.average((k[:,1]+k[:,2]+k[:,3])/3,weights=k[:,4]))
    a[d]={n:100*(p/y-1) for n,p in arms.items()}
res={n:{'mae_pp':float(np.mean([abs(v[n]) for v in a.values()])),'max_abs_pp':max(abs(v[n]) for v in a.values()),'best_n':sum(abs(v[n])==min(map(abs,v.values())) for v in a.values())} for n in next(iter(a.values()))}
print(json.dumps(dict(n=len(a),summary=res,spot_error_sign_flip_vs_time=sum(np.sign(v['spot'])!=np.sign(v['time_mean']) for v in a.values())),default=float))
