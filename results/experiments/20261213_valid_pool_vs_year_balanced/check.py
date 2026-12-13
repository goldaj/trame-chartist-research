import hashlib, json, sys
from pathlib import Path
import numpy as np

def calc(n,s):
    r=s/n
    w=n/n.sum(axis=0)/2
    f=np.full_like(w,1/w.size)
    pooled=np.mean(s.sum(axis=0)/n.sum(axis=0))
    assert np.isclose(pooled,(r*w).sum())
    return dict(pooled=float(pooled), macro=float(r.mean()), year=r.mean(axis=1).tolist(),
                weights_pool=w.tolist(), bound_for_3pp=float(np.abs(w-f).sum()*.03))

n=np.array([[900,100],[100,900]])
base=n*55//100
cand=n*np.array([[46,65],[65,46]])//100
a,b=calc(n,base),calc(n,cand)
assert np.allclose(np.array(b['year'])-a['year'],0.005)
assert np.isclose(b['pooled']-a['pooled'],-0.071)

path=Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
with np.load(path) as z:
    t,y,p,q=[z[k].reshape(-1) for k in ("t","y","additive","prior")]
assert len(t)==len(y)==len(p)==len(q)==1826 and len(t)==len(set(t))
assert np.all(np.diff(t)==86400) and t[0]==1483228800 and t[-1]<1640995200 and set(y)=={0,1}
year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
assert set(year)==set(range(2017,2022))
correct=(p>q)==y
N=np.array([[np.sum((year==a)&(y==k)) for k in [0,1]] for a in range(2017,2022)])
S=np.array([[np.sum((year==a)&(y==k)&correct) for k in [0,1]] for a in range(2017,2022)])
r=calc(N,S)
assert round(100*r["pooled"],3)==54.521
print(json.dumps({"synthetic": {"base":a,"candidate":b}, "historical_TWIN":r},indent=2))
