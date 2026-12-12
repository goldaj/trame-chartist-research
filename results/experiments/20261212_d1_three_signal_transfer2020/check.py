from datetime import datetime, timezone
import json
import runpy
import sys
import numpy as np

def ts(x):
    return int(datetime.fromisoformat(x).replace(tzinfo=timezone.utc).timestamp())

router,*args=sys.argv[1:]
sys.argv=[router,*args]
r=runpy.run_path(router)
t,o,y,base,votes=[r[k] for k in ("t","o","y","base","votes")]
mask=np.zeros(len(t),dtype=bool)
mask[r["b"]["ix"]]=True
mask &= (o>=ts("2020-01-01")) & (o<ts("2021-01-01"))
assert mask.sum()>320 and t.max()<ts("2022-01-01")
f=votes>=2
p=base ^ f
def stat(m):
    def ba(pred):
        return float((pred[m&y].mean()+(~pred[m&~y]).mean())/2)
    return dict(n=int(m.sum()),twin=ba(base),vote=ba(p),
                fixed=int(sum(m&f&(y!=base))),harmed=int(sum(m&f&(y==base))))
months=o.astype("datetime64[s]").astype("datetime64[M]")
_,ix=np.unique(months[mask],return_inverse=True)
weights=[p[mask]&y[mask],base[mask]&y[mask],y[mask],
         ~p[mask]&~y[mask],~base[mask]&~y[mask],~y[mask]]
blocks=np.array([np.bincount(ix,weights=w) for w in weights]).T
draw=np.random.default_rng(20261212).integers(len(blocks),size=(2000,len(blocks)))
a,b,c,d,e,g=blocks[draw].sum(axis=1).T
delta=((a-b)/c+(d-e)/g)/2
print(json.dumps(dict(all=stat(mask),first=stat(mask&(o<ts("2020-07-01"))),
                       second=stat(mask&(o>=ts("2020-07-01"))),
                       ci=np.quantile(delta,[.025,.975]).tolist(),blocks=len(blocks)),sort_keys=True))
