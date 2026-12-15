from pathlib import Path
from collections import defaultdict
import hashlib,io,csv,json,sys,zipfile
import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
p,src=map(Path,sys.argv[1:3])
with zipfile.ZipFile(p) as z:blob=z.read("obs.,_initial_release_only.csv")
PIN="0a899de2c2adeae414f9420c41ef1e62fbab74f0ff1e516586db4623b2fd451f"
SPIN="a89cd5a1ee110c826cee8986f4a4cefa675e95ccc51c14b00f04405b288e0afa"
assert hashlib.sha256(blob).hexdigest()==PIN and hashlib.sha256(src.read_bytes()).hexdigest()==SPIN
def day(x):return np.datetime64(x,"D").astype(int)
END=day("2022")
ed=defaultdict(list);seen=set()
for r in csv.DictReader(io.StringIO(blob.decode("utf-8-sig"))):
    d,a=day(r["period_start_date"]),day(r["realtime_start_date"])+2
    if not day("2017")<=d<=a<END:continue
    try:v=float(r["DCOILBRENTEU"])
    except ValueError:continue
    if not np.isfinite(v) or v<=0:continue
    assert d not in seen;seen.add(d);ed[a].append((d,v))
def admit(ed):
    E=[];last=-1
    for a,B in sorted(ed.items()):
        s=sorted(B);d,v=s[-1]
        if d<=last:continue
        L=np.log([q for k,q in s]);total=np.abs(np.diff(L)).sum()
        E.append((a,d,v,len(B),a-d,L[-1]-L[0],(L[-1]-L[0])/total if total else 0))
        last=d
    return np.asarray(E)
E=admit(ed);a=E[:,0].astype(int)
j=a[len(a)//2]
other={k:[(d,v if k<=j else v*7) for d,v in B] for k,B in ed.items()}
np.testing.assert_equal(admit(other)[a<=j],E[a<=j])
assert np.all(np.diff(a)>0) and np.all(np.diff(E[:,1])>0)
r=np.diff(np.log(E[:,2]));origin=np.arange(10,len(E)-1)
R=r[origin[:,None]-np.arange(10,0,-1)];Y=r[origin]>0
o=a[origin];t=a[origin+1]
raw=src.read_text();i=raw.index("def process");k=raw.index("def score")
S=dict(np=np,minimize=minimize,expit=expit,y=Y)
exec(compile(raw[i:k],str(src),"exec"),S)
fit=S["fit"];process=S["process"];tr=t<day("2020")
A=np.c_[R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)]
V=R[:,-8:];W=np.sign(V).astype(int)*(1+(np.abs(V)>np.median(np.abs(V[tr]))))
F=np.array([process(w)[0][0] for w in W.tolist()])
C=E[origin,3:5];L=E[origin,5:7]
P={k:fit(v,tr) for k,v in dict(simple=A,strict=np.c_[A,F],clock=np.c_[A,C],batch_path=np.c_[A,C,L]).items()}
P["constant"]=np.full(len(Y),.5)
results={}
for year in ("2020","2021"):
    m=(o>=day(year))&(t<day(str(int(year)+1)));yy=Y[m]
    assert not np.any(m&tr)
    group=o[m].astype("datetime64[D]").astype("datetime64[M]")
    _,g=np.unique(group,return_inverse=True)
    N=np.c_[np.bincount(g,weights=yy),np.bincount(g,weights=~yy)]
    rg=np.random.default_rng(20261215);I=rg.integers(len(N),size=(1200,len(N)))
    d=N[I].sum(1);J=np.all(d>0,axis=1);base=(P["simple"][m]>.5)==yy
    res={}
    for k,W in P.items():
        w=W[m];h=(w>.5)==yy;v=h.astype(int)-base.astype(int)
        B=np.c_[np.bincount(g,weights=v*yy),np.bincount(g,weights=v*~yy)]
        delta=100*(B[I[J]].sum(1)/d[J]).mean(1)
        res[k]=dict(ba=float((h[yy].mean()+h[~yy].mean())/2),brier=float(np.square(w-yy).mean()),
          repairs=int(sum(h&~base)),harms=int(sum(~h&base)),ci_pp=np.quantile(delta,[.025,.975]).tolist())
    results[year]=dict(test_n=int(sum(m)),scores=res)
print(json.dumps(dict(release_days=len(ed),frontier_advances=len(a),observations=len(seen),train_n=int(sum(tr)),results=results),indent=2))
