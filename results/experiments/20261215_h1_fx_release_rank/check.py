from pathlib import Path
import csv,hashlib,io,json,sys,zipfile
import numpy as np
from research.token_grammar.triscope import fit
p0=Path(sys.argv[1]);q0=Path("exotic54/private_predictions.npz")
pins=["0e7bfcc0e5213fb4573f317eeebbfccbc969efe15140c971551b54a4d64cd6db","ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"]
with zipfile.ZipFile(p0) as z:data=z.read("obs.,_initial_release_only.csv")
assert [hashlib.sha256(b).hexdigest() for b in [data,q0.read_bytes()]]==pins
t,y,p,q=[np.load(q0)[j] for j in ("t","y","prior","cut")]
H=3600;DAY=24*H
def stamp(s):return int(np.datetime64(s,"s").astype(int))
assert len(t)==43800 and t.max()<stamp("2022")
D={}
for x in csv.DictReader(io.StringIO(data.decode("utf-8-sig"))):
    d=stamp(x["period_start_date"]);v=stamp(x["realtime_start_date"]);assert d<=v
    if max(d,v)>=stamp("2022"):continue
    try:c=float(x["DEXUSEU"])
    except ValueError:continue
    if np.isfinite(c) and c>0:D.setdefault(v+2*DAY,[]).append((d,c))
keys=np.array(sorted(D))
def words(D):
    X=[];observed={}
    for i,k in enumerate(keys):
        v=np.array([p for j,p in sorted(D[k])])
        hist=[observed[j] for j in sorted(observed)[-5:]]
        previous=hist[-1] if hist else v[0]
        if len(hist)==5:
            X.append([len(v)/10,np.log(v[-1]/previous),np.sign(v[-1]-hist).mean(),np.sign(v[0]-hist).mean()])
        else:X.append([np.nan]*4)
        observed.update(D[k])
    return np.array(X)
def join(o,D,lag):
    O=o-lag*DAY;k=np.searchsorted(keys,O,side="right")-1;sel=np.maximum(k,0)
    delta=O-keys[sel];ok=(k>=1)&(delta>=0)&(delta<DAY)
    X=words(D)[sel];ok &= np.isfinite(X[:,0]);X=np.nan_to_num(X);d=(delta%DAY)/DAY
    return np.c_[X[:,0],np.sin(2*np.pi*d),np.cos(2*np.pi*d),X[:,1:]],ok,keys[sel]
o=t-H;A,ok,b=join(o,D,0);L,ql,l=join(o,D,1)
i=np.flatnonzero(ok)[0]
D1={k:[(d,p if k<=o[i] else 5*p) for d,p in x] for k,x in D.items()}
np.testing.assert_equal(A[i],join(o[i:i+1],D1,0)[0][0])
year=o.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
W={"CUT":q};counts={}
for k,F,z,J in [("calendar",A[:,:3],ok,b),("endpoint",A[:,:4],ok,b),("rank",np.c_[A[:,:3],A[:,4:]],ok,b),("delay24_rank",np.c_[L[:,:3],L[:,4:]],ql,l)]:
    w=q.copy();counts[k]={}
    for yr in (2019,2020,2021):
        split=stamp(str(yr));tr=z&(t<split-DAY);ev=z&(year==yr)
        n=len(np.unique(J[tr]));counts[k][yr]=[n,int(sum(ev)),len(np.unique(J[ev]))]
        if n>=20 and ev.any():w[ev]=fit(F,q,y,tr,ev)
    assert np.array_equal(w[~z],q[~z]);W[k]=w
out={}
for yr in (2019,2020,2021):
    m=year==yr;Y=y[m];base=(q[m]>p[m])==Y
    _,g=np.unique(o[m]//(7*DAY),return_inverse=True)
    D0=np.c_[np.bincount(g,weights=Y),np.bincount(g,weights=~Y)]
    rng=np.random.default_rng(20261215);ix=rng.integers(len(D0),size=(2000,len(D0)));z=D0[ix].sum(1)
    Q={}
    for k,W0 in W.items():
        w=W0[m];h=(w>p[m])==Y;v=h.astype(int)-base.astype(int)
        N=np.c_[np.bincount(g,weights=v*Y),np.bincount(g,weights=v*~Y)]
        d=100*(N[ix].sum(1)/z).mean(1)
        Q[k]=dict(ba=float((h[Y].mean()+h[~Y].mean())/2),brier=float(np.square(w-Y).mean()),
                  repairs=int(sum(h&~base)),harms=int(sum(~h&base)),ci_pp=np.quantile(d,[.025,.975]).tolist())
    out[yr]=dict(n=int(sum(m)),scores=Q)
print(json.dumps(dict(pins=pins,counts=counts,results=out),indent=2))
