import csv,hashlib,json,sys
from pathlib import Path
import numpy as np
from research.token_grammar.triscope import fit
DAY=86400
src=Path(sys.argv[1])
ref=Path("daily39/private_predictions.npz")
pins=["c06b238128a10fa8c994584116e7db9530061dbf2252764871f96cba351a13de","2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"]
assert [hashlib.sha256(j.read_bytes()).hexdigest() for j in [src,ref]]==pins
t,y,p,q=[np.load(ref)[j] for j in ["t","y","prior","additive"]]
assert len(t)==1826 and t.max()<np.datetime64("2022-01-01","s").astype(int)
obs=[]
for r in csv.DictReader(src.open()):
    d=np.datetime64(r["observation_date"],"D").astype(int)
    if d>=np.datetime64("2022-01-01","D").astype(int):break
    try:v=float(r["DCOILBRENTEU"])
    except ValueError:continue
    if np.isfinite(v) and v>0:obs.append((d,v))
d,v=np.array(obs).T;d=d.astype(int);assert np.all(np.diff(d)>0)
o=t//DAY-1
def join(o,d,v,lag):
    a=o-lag
    k=np.searchsorted(d,a,side="right")-1
    j=np.maximum(k,1)
    age=a-d[j]
    ok=(k>=1)&(age<=7)
    assert np.all(d[j[ok]]<=a[ok])
    common=np.c_[ok,np.where(ok,age/7,0)]
    return common,np.where(ok,np.log(v[j]/v[j-1]),0),ok
A,r,m=join(o,d,v,3);Z,s,n=join(o,d,v,10)
assert np.all(A[~m]==0)
i=np.flatnonzero(m)[-1]; future=np.where(d>o[i]-3,v*7,v)
np.testing.assert_array_equal(join(o[i:i+1],d,v,3)[1],join(o[i:i+1],d,future,3)[1])
labels=["TWIN","age","age_plus_brent","delayed_age","delayed_age_plus_brent"]
pred=np.tile(q[:,None],(1,len(labels)));year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
for yr in range(2017,2022):
    k=int(np.datetime64(str(yr),"s").astype(int))
    tr=t<k-20*DAY;ev=year==yr
    for j,M in enumerate([A,np.c_[A,r],Z,np.c_[Z,s]],1):
        if tr.sum()>=90:pred[ev,j]=fit(M,q,y,tr,ev)
hit=(pred>p[:,None])==y[:,None]
def ba(h,z):
    return float((h[z].mean()+h[~z].mean())/2)
def deltas(h,k):
    return int(sum(h&~k)),int(sum(~h&k))
mo=t.astype("datetime64[s]").astype("datetime64[M]")
groups=[np.flatnonzero(mo==j) for j in np.unique(mo)]
rng=np.random.default_rng(20261215)
draws=[np.concatenate([groups[x] for x in rng.integers(len(groups),size=len(groups))]) for _ in range(1000)]
metrics={}
for i,l in enumerate(labels):
    base=hit[:,0];h=hit[:,i]
    metrics[l]=dict(ba=ba(h,y),brier=float(np.mean((pred[:,i]-y)**2)),fix_harm=deltas(h,base),
        ci_vs_TWIN=np.quantile([ba(h[x],y[x])-ba(base[x],y[x]) for x in draws],[.025,.975]).tolist(),
        annual={str(yr):ba(h[year==yr],y[year==yr]) for yr in range(2017,2022)})
out=dict(n=len(y),pins=pins,observations=len(d),available=[int(m.sum()),int(n.sum())],scores=metrics,
    incremental_ci=np.quantile([ba(hit[x,2],y[x])-ba(hit[x,1],y[x]) for x in draws],[.025,.975]).tolist())
print(json.dumps(out,indent=2))
