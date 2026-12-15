import csv,hashlib,io,json,sys,zipfile
from pathlib import Path
import numpy as np
from research.token_grammar.triscope import fit
DAY=86400
src=Path(sys.argv[1]);ref=Path("daily39/private_predictions.npz")
pins=["0a899de2c2adeae414f9420c41ef1e62fbab74f0ff1e516586db4623b2fd451f","2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"]
with zipfile.ZipFile(src) as z:blob=z.read("obs.,_initial_release_only.csv")
assert [hashlib.sha256(j).hexdigest() for j in [blob,ref.read_bytes()]]==pins
t,y,p,q=[np.load(ref)[j] for j in ["t","y","prior","additive"]]
assert len(t)==1826 and t.max()<np.datetime64("2022-01-01","s").astype(int)
obs=[]
for r in csv.DictReader(io.StringIO(blob.decode("utf-8-sig"))):
    d=np.datetime64(r["period_start_date"],"D").astype(int)
    a=np.datetime64(r["realtime_start_date"],"D").astype(int)
    if max(d,a)>=np.datetime64("2022-01-01","D").astype(int):continue
    try:v=float(r["DCOILBRENTEU"])
    except ValueError:continue
    if np.isfinite(v) and v>0:obs.append((d,a+2,v))
d,a,v=np.asarray(sorted(obs)).T
d=d.astype(int);a=a.astype(int);assert len(d)==1281 and np.all(np.diff(d)>0) and np.all(a>=d+2)
o=t//DAY-1
def join(o,d,a,v,lag):
    X=[];unknown=[]
    for actual in o:
        clock=actual-lag; d0=np.flatnonzero(a<=clock)
        if len(d0)<2 or clock-a[d0[-1]]>7:
            X.append((0,0,0,0));unknown.append(True);continue
        i,j=d0[-2:];assert a[i]<=clock and a[j]<=clock and d[i]<d[j]
        X.append((1,(clock-a[j])/7,(clock-d[j])/14,np.log(v[j]/v[i])));unknown.append(False)
    return np.array(X),~np.asarray(unknown)
A,m=join(o,d,a,v,0);Z,n=join(o,d,a,v,7)
i=np.flatnonzero(m)[20]; future=np.where(a>o[i],v*7,v)
np.testing.assert_equal(join(o[i:i+1],d,a,v,0)[0],join(o[i:i+1],d,a,future,0)[0])
assert np.min(a-d)>=2
labels=["TWIN","safe_age","safe_age_plus_brent","delayed_age","delayed_age_plus_brent"]
pred=np.tile(q[:,None],(1,len(labels)));year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
for yr in range(2017,2022):
    k=int(np.datetime64(str(yr),"s").astype(int))
    tr=t<k-20*DAY;ev=year==yr
    for j,M in enumerate([A[:,:3],A,Z[:,:3],Z],1):
        if tr.sum()>=90:pred[ev,j]=fit(M,q,y,tr,ev)
hit=(pred>p[:,None])==y[:,None]
def ba(h,z):return float((h[z].mean()+h[~z].mean())/2)
def deltas(h,k):return int(sum(h&~k)),int(sum(~h&k))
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
